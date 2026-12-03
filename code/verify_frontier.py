#!/usr/bin/env python3
"""Compare real-envelope readout designs in a one-port linear resonator."""

import argparse
import csv
from dataclasses import dataclass
from functools import lru_cache
from math import sqrt
import sys

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import legder, leggauss, legval, legvander
from scipy.linalg import eigh, null_space
from scipy.optimize import brentq


@lru_cache
def quadrature(order):
    nodes, weights = leggauss(order)
    return (nodes + 1) / 2, weights / 2


@dataclass(frozen=True)
class Model:
    kappa: float
    chi: float
    duration: float
    photons: float

    @property
    def linewidth(self):
        return self.kappa * self.duration

    @property
    def shift(self):
        return self.chi * self.duration

    @property
    def residual_scale(self):
        return self.linewidth * self.photons

    @property
    def signal_scale(self):
        return 4 * (self.linewidth * self.shift) ** 2 * self.photons


@dataclass(frozen=True)
class Projection:
    signal: np.ndarray
    endpoint: np.ndarray
    derivative: np.ndarray | None = None


@dataclass(frozen=True)
class Solution:
    contrast: float
    residual: float
    upper: float
    photon_fraction: float = 1.0
    slope: float | None = None


def response_kernel(lag, model):
    # sin(chi*T*lag)/(chi*T), evaluated without division by a small shift.
    return np.exp(-model.linewidth * lag / 2) * lag * np.sinc(model.shift * lag / np.pi)


def endpoint_kernel(lag, model):
    real = np.exp(-model.linewidth * lag / 2) * np.cos(model.shift * lag)
    # Keep the imaginary row divided by -chi*T until applying a positive cap.
    return np.stack((real, response_kernel(lag, model)))


def gram(values, weights):
    return values.T @ (weights[:, None] * values)


def legendre_projection(model, degree, order, *, tapered=False):
    """Project the cavity convolution onto an orthonormal real drive basis."""
    x, weights = quadrature(order)
    normalizations = np.sqrt(2 * np.arange(degree + 1) + 1)

    def basis(points):
        values = legvander(2 * points - 1, degree) * normalizations
        if tapered:
            values *= (points * (1 - points))[..., None]
        return values

    derivatives = None
    if tapered:
        # Whiten the L2 inner product after multiplying by the taper.
        basis_at_nodes = basis(x)
        _, singular, rotation = np.linalg.svd(
            np.sqrt(weights[:, None]) * basis_at_nodes, full_matrices=False
        )
        whitening = rotation.T / singular
        raw = legvander(2 * x - 1, degree) * normalizations
        derivative_values = np.zeros_like(raw)
        for n in range(1, degree + 1):
            coefficient = np.zeros(n + 1)
            coefficient[n] = normalizations[n]
            derivative_values[:, n] = 2 * legval(2 * x - 1, legder(coefficient))
        derivative_values = (
            (1 - 2 * x[:, None]) * raw
            + (x * (1 - x))[:, None] * derivative_values
        )
        derivatives = gram(derivative_values @ whitening, weights)
    else:
        whitening = np.eye(degree + 1)

    points = x[:, None] * x[None, :]
    lag = x[:, None] - points
    kernel = x[:, None] * weights * response_kernel(lag, model)
    output = np.einsum("ij,ijk->ik", kernel, basis(points)) @ whitening
    endpoint = (endpoint_kernel(1 - x, model) * weights) @ basis(x) @ whitening
    return Projection(gram(output, weights), endpoint, derivatives)


def segment_projection(model, boundaries, order):
    """Orthogonal constant-amplitude basis, integrating on each segment separately."""
    nodes, weights = quadrature(order)
    starts = boundaries[:-1]
    widths = np.diff(boundaries)
    output_time = (starts[:, None] + widths[:, None] * nodes).ravel()
    output_weights = (widths[:, None] * weights).ravel()
    active_widths = np.clip(output_time[:, None] - starts, 0, widths)
    integration_points = starts[None, :, None] + active_widths[:, :, None] * nodes
    # Unused segments have active_width=0. Set their lags to zero as well.
    lag = np.maximum(output_time[:, None, None] - integration_points, 0)
    output = (response_kernel(lag, model) @ weights) * active_widths / np.sqrt(widths)
    endpoint_time = starts[:, None] + widths[:, None] * nodes
    endpoint = (endpoint_kernel(1 - endpoint_time, model) @ weights) * np.sqrt(widths)
    return Projection(gram(output, output_weights), endpoint)


def drachma(model, order):
    """Unit-energy sin^3 response, mapped to the drive by the two-pole inverse."""
    x, weights = quadrature(order)
    s, c = np.sin(np.pi * x), np.cos(np.pi * x)
    profile = s**3
    first = 3 * np.pi * s**2 * c
    second = 3 * np.pi**2 * (2 * s * c**2 - s**3)
    third = 3 * np.pi**3 * c * (2 * c**2 - 7 * s**2)
    return inverse_shaped(model, weights, profile, first, second, third)


def polynomial_witness(model, order):
    """Fixed exact-reset response with an endpoint-vanishing drive."""
    x, weights = quadrature(order)
    coordinate = Polynomial([0, 1])
    centered = 2 * coordinate - 1
    profile = (coordinate * (1 - coordinate))**3 * (1 - 0.55 * centered**2 + 0.15 * centered**4)
    return inverse_shaped(model, weights, *(profile.deriv(n)(x) for n in range(4)))


def inverse_shaped(model, weights, profile, first, second, third):
    product = (model.linewidth / 2) ** 2 + model.shift**2
    drive = second + model.linewidth * first + product * profile
    derivative = third + model.linewidth * second + product * first
    energy = weights @ drive**2
    value = weights @ profile**2 / energy
    return Solution(value, 0.0, value, slope=sqrt(weights @ derivative**2 / energy))


def optimize(projection, shift, cap):
    """Solve the projected problem and return a feasible value and a dual bound."""
    signal, endpoint = projection.signal, projection.endpoint

    def solution(vector, upper):
        norm = vector @ vector
        residual = np.sum(((endpoint @ vector) * [1, shift]) ** 2)
        if cap > 0 and residual > cap:
            scale = cap / residual
            vector = vector * sqrt(scale)
            norm *= scale
            residual = cap
        slope = None
        if projection.derivative is not None and norm:
            slope = sqrt(max(0.0, vector @ projection.derivative @ vector) / norm)
        return Solution(float(vector @ signal @ vector), float(residual), float(upper),
                        float(norm), slope)

    if cap == 0:
        # Two independent constraints even if chi*T is small.
        space = null_space(endpoint)
        values, vectors = eigh(space.T @ signal @ space)
        return solution(space @ vectors[:, -1], values[-1])

    # Work in a basis in which the endpoint penalty has only a 2x2 block.
    # This avoids spreading a large multiplier into its exact null space.
    _, _, axes = np.linalg.svd(endpoint, full_matrices=True)
    rotation = axes.T.copy()
    endpoint_active = endpoint @ rotation[:, :2]
    endpoint_active[1] *= shift
    _, singular, penalty_axes = np.linalg.svd(endpoint_active)
    penalty = singular**2
    rotation[:, :2] = rotation[:, :2] @ penalty_axes.T
    rotated_signal = rotation.T @ signal @ rotation
    free_upper = eigh(signal, eigvals_only=True)[-1]
    eigen_tolerance = 1e-12 * free_upper

    def weighted_eigenspace(multiplier):
        weighted = rotated_signal.copy()
        weighted[:2, :2] -= np.diag(multiplier * penalty)
        hard = np.flatnonzero(-np.diag(weighted) > 100 * free_upper)
        if not hard.size:
            values, vectors = eigh(weighted)
            return values[-1], vectors[:, values >= values[-1] - eigen_tolerance]

        # Very small caps can make the penalized matrix large compared with
        # the sought eigenvalue. Eliminate the large negative directions by
        # a Schur complement before solving for the top of the spectrum.
        remaining = np.setdiff1d(np.arange(len(weighted)), hard)
        eliminated = weighted[np.ix_(hard, hard)]
        coupling = weighted[np.ix_(hard, remaining)]
        retained = weighted[np.ix_(remaining, remaining)]

        def schur(value):
            lift = np.linalg.solve(value * np.eye(len(hard)) - eliminated, coupling)
            return retained + coupling.T @ lift, lift

        def difference(value):
            effective, _ = schur(value)
            return eigh(effective, eigvals_only=True)[-1] - value

        value = brentq(difference, 0, free_upper + eigen_tolerance,
                       xtol=1e-14 * free_upper, rtol=1e-14)
        effective, lift = schur(value)
        values, local = eigh(effective)
        top = local[:, values >= values[-1] - eigen_tolerance]
        full = np.empty((len(weighted), top.shape[1]))
        full[remaining] = top
        full[hard] = lift @ top
        return value, np.linalg.qr(full, mode="reduced")[0]

    def top_residual(multiplier):
        _, vectors = weighted_eigenspace(multiplier)
        top_active = vectors[:2, -1]
        return penalty @ top_active**2

    if top_residual(0.0) <= cap:
        value, vectors = weighted_eigenspace(0.0)
        return solution(rotation @ vectors[:, -1], value)

    hi = max(free_upper / max(penalty), 1.0)
    while top_residual(hi) > cap:
        hi *= 2
        if not np.isfinite(hi):
            raise ArithmeticError("could not bracket the terminal-occupancy multiplier")
    multiplier = brentq(
        lambda weight: top_residual(weight) / cap - 1,
        0.0, hi, xtol=1e-13, rtol=1e-14, maxiter=200,
    )
    value, upper_space = weighted_eigenspace(multiplier)
    bound = value + multiplier * cap
    realized_residual, directions = eigh(upper_space[:2].T @ (penalty[:, None] * upper_space[:2]))
    # At an eigenvalue crossing, interpolate within the leading eigenspace.
    if realized_residual[0] < cap < realized_residual[-1]:
        fraction = (cap - realized_residual[0]) / (realized_residual[-1] - realized_residual[0])
        direction = sqrt(1 - fraction) * directions[:, 0] + sqrt(fraction) * directions[:, -1]
        vector = rotation @ upper_space @ direction
    else:
        vector = rotation @ upper_space[:, -1]
    return solution(vector, bound)


def comparisons(model, degree, order, epsilons):
    full = legendre_projection(model, degree, order)
    tapered = legendre_projection(model, degree, order, tapered=True)
    segments = segment_projection(model, np.array([0, 0.15, 0.30, 0.70, 0.85, 1.0]), order)
    sin3 = drachma(model, order)
    polynomial = polynomial_witness(model, order)
    for epsilon in epsilons:
        cap = epsilon / model.residual_scale
        yield epsilon, {
            "Legendre": optimize(full, model.shift, cap),
            "Tapered": optimize(tapered, model.shift, cap),
            "DRACHMA sin^3": sin3,
            "Smooth polynomial": polynomial,
            "CLEAR-style": optimize(segments, model.shift, cap),
        }


def self_test():
    roots = np.array([
        brentq(lambda b: np.cos(b) * np.cosh(b) - 1, 4.5, 5.0),
        brentq(lambda b: np.tan(b) + np.tanh(b), 2.0, 3.0),
        brentq(lambda b: np.cos(b) * np.cosh(b) + 1, 1.6, 2.0),
    ])
    short = Model(1, 0.8, 1e-4, 1)
    projection = legendre_projection(short, 20, 60)
    common_zero = null_space(projection.endpoint[0:1])
    observed = np.array([
        optimize(projection, short.shift, 0).contrast,
        eigh(common_zero.T @ projection.signal @ common_zero, eigvals_only=True)[-1],
        optimize(projection, short.shift, 1).contrast,
    ])
    np.testing.assert_allclose(observed, roots**-4, rtol=2e-4)

    model = Model(1, 0.8, 1, 1)
    epsilons = [0.0, 1e-10, 1e-4, 1e-2, 0.25, 1.0]
    runs = list(comparisons(model, 16, 48, epsilons))
    previous = 0
    for epsilon, designs in runs:
        optimum = designs["Legendre"]
        assert optimum.contrast >= previous - 1e-12
        previous = optimum.contrast
        for result in designs.values():
            assert result.residual * model.residual_scale <= epsilon + 1e-12
            assert result.photon_fraction <= 1 + 1e-12
            assert -1e-12 <= result.upper - result.contrast < 1e-9
            assert result.contrast <= optimum.contrast + 1e-8
    for duration in (0.1, 1, 4):
        check_model = Model(1, 0.8, duration, 1)
        smooth = polynomial_witness(check_model, 48)
        source = drachma(check_model, 48)
        assert smooth.slope < source.slope
        assert smooth.contrast > source.contrast

    tiny = optimize(projection, short.shift, 1e-20)
    assert tiny.contrast > observed[0]
    assert abs(tiny.upper - tiny.contrast) < 1e-10

    # An exact diagonal example switches leading eigenspaces when mu=1.
    switching = Projection(np.diag([2.0, 1.0, 0.5]), np.array([[1, 0, 0], [0, 0, 1]]))
    crossing = optimize(switching, 1, 0.3)
    np.testing.assert_allclose([crossing.contrast, crossing.residual, crossing.upper],
                               [1.3, 0.3, 1.3], rtol=1e-11)

    refined = dict(comparisons(model, 24, 80, epsilons))
    for epsilon, designs in runs:
        np.testing.assert_allclose(
            designs["Legendre"].contrast, refined[epsilon]["Legendre"].contrast,
            rtol=2e-8,
        )
    print("Self-test passed: short-time constants, caps, dual crossing, and refinement.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kappa", type=float, default=1.0)
    parser.add_argument("--chi", type=float, default=0.8)
    parser.add_argument("--duration", type=float, nargs="+", default=[0.1, 1.0, 4.0])
    parser.add_argument("--photons", type=float, default=1.0)
    parser.add_argument("--epsilon", type=float, nargs="+",
                        help="terminal mean-photon caps (default: scaled caps 0, 1e-4, 1e-2, 0.25)")
    parser.add_argument("--degree", type=int, default=20)
    parser.add_argument("--order", type=int, default=60)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if (not all(np.isfinite(x) and x > 0 for x in [args.kappa, args.photons, *args.duration])
            or not np.isfinite(args.chi) or args.chi == 0):
        parser.error("require finite, positive kappa, duration and photons, and nonzero finite chi")
    if args.epsilon is not None and not all(np.isfinite(x) and x >= 0 for x in args.epsilon):
        parser.error("require finite, nonnegative epsilon")
    if args.degree < 2 or args.order < args.degree + 8:
        parser.error("require degree >= 2 and order >= degree + 8")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["T", "epsilon", "family", "D", "residual", "D_normalized",
                     "projected_dual_gap", "photon_fraction", "rms_dimensionless_slope"])
    for duration in args.duration:
        model = Model(args.kappa, args.chi, duration, args.photons)
        epsilons = args.epsilon
        if epsilons is None:
            epsilons = [value * model.residual_scale for value in [0, 1e-4, 1e-2, 0.25]]
        for epsilon, designs in comparisons(model, args.degree, args.order, epsilons):
            for name, result in designs.items():
                writer.writerow([duration, epsilon, name, result.contrast * model.signal_scale,
                                 result.residual * model.residual_scale, result.contrast,
                                 result.upper - result.contrast, result.photon_fraction,
                                 result.slope])


if __name__ == "__main__":
    main()
