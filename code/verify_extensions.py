"""Galerkin checks of the bandwidth and projected-receiver limits."""

import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss
from scipy.linalg import eigvalsh, null_space


def history_basis(derivative_order, nodes, degree=28):
    polynomials = []
    for n in range(degree + 1):
        curvature = np.sqrt(2 * n + 1) * Legendre.basis(n, domain=[0, 1])
        polynomials.append(curvature.integ(derivative_order, lbnd=0))

    def basis(j, positions):
        return np.stack([p.deriv(j)(positions) for p in polynomials], axis=-1)

    return [basis(j, nodes) for j in range(derivative_order + 1)], [
        basis(j, 1.0) for j in range(derivative_order)
    ]


def largest_ratio(signal, energy, rows):
    if rows:
        basis = null_space(np.array(rows))
        signal = basis.T @ signal @ basis
        energy = basis.T @ energy @ basis
    return eigvalsh(signal, energy)[-1]


def bandwidth_constants(nodes, weights, duration=0.0):
    kappa, chi, bandwidth = 1.0, 0.7, 2.3
    gamma = kappa / 2
    q = gamma ** 2 + chi ** 2
    (f, fp, fpp, fppp), (end_f, end_fp, end_fpp) = history_basis(3, nodes)
    command = (
        fppp + (kappa + bandwidth) * duration * fpp
        + (q + bandwidth * kappa) * duration ** 2 * fp
        + bandwidth * q * duration ** 3 * f
    )
    signal = f.T @ (weights[:, None] * f)
    energy = command.T @ (weights[:, None] * command)
    common = end_fp + gamma * duration * end_f
    actuator = end_fpp + kappa * duration * end_fp + q * duration ** 2 * end_f
    cavity_conditions = [[end_f, common], [common], []]
    return np.array([
        [largest_ratio(signal, energy, rows + extra) for extra in ([], [actuator])]
        for rows in cavity_conditions
    ])


def projected_constants(nodes, weights):
    (f, _, fpp), (end_f, end_fp) = history_basis(2, nodes)
    affine = np.column_stack((np.ones_like(nodes), nodes))
    nuisance, _ = np.linalg.qr(np.sqrt(weights)[:, None] * affine)
    weighted_f = np.sqrt(weights)[:, None] * f
    projected = weighted_f - nuisance @ (nuisance.T @ weighted_f)
    signal = projected.T @ projected
    energy = fpp.T @ (weights[:, None] * fpp)
    return np.array([
        largest_ratio(signal, energy, rows) for rows in ([end_f, end_fp], [end_fp], [])
    ])


def main():
    nodes, weights = leggauss(100)
    nodes, weights = (nodes + 1) / 2, weights / 2
    expected_bandwidth = np.array([
        [0.0000275987142, 0.0000162525230],
        [0.0010401614733, 0.0005508214779],
        [0.0082468063390, 0.0043142712346],
    ])
    limiting_bandwidth = bandwidth_constants(nodes, weights)
    np.testing.assert_allclose(limiting_bandwidth, expected_bandwidth, rtol=2e-6)
    finite_bandwidth = bandwidth_constants(nodes, weights, duration=1e-4)
    np.testing.assert_allclose(finite_bandwidth, limiting_bandwidth, rtol=1.7e-4)

    carryover = projected_constants(nodes, weights)
    neutral_reset = (2 * np.pi) ** -4
    free_reset = 4.730040744862704 ** -4
    np.testing.assert_allclose(carryover, [neutral_reset, neutral_reset, free_reset], rtol=1e-8)
    print('One-pole limits, bare actuator cutoff and exact actuator termination:')
    for row in limiting_bandwidth:
        print(*(f'{value:.11g}' for value in row))
    print('Projected receiver limits:', *(f'{value:.11g}' for value in carryover))


if __name__ == '__main__':
    main()
