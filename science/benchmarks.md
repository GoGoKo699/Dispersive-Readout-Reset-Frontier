# Pulse comparisons at matched resources

The comparisons use the same linear resonator, initial vacuum and shared real drive. Every design uses the same interval, with a budget of $`N`$ incident photons and a worst-branch terminal occupancy cap $`\varepsilon`$. The signal integrates over that interval only. The table reports $`C=D/(4\kappa^2\chi^2NT^4)`$ at $`\kappa=1`$, $`\chi=0.8`$ and $`N=1`$. Here $`\rho=\varepsilon/(\kappa NT)`$.

| $`\kappa T`$ | $`\rho`$ | Legendre | Tapered Legendre | Five segments | DRACHMA sine cubed |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.1 | 0 | 0.00199813 | 0.00196908 | 0.00180178 | 0.00114084 |
| 0.1 | 0.0001 | 0.01176866 | 0.01170419 | 0.01121742 | 0.00114084 |
| 0.1 | 0.01 | 0.03830265 | 0.03792940 | 0.03540462 | 0.00114084 |
| 1 | 0 | 0.00203353 | 0.00200374 | 0.00182486 | 0.00115792 |
| 1 | 0.01 | 0.01259441 | 0.01252979 | 0.01192957 | 0.00115792 |
| 1 | 0.25 | 0.04064251 | 0.04038881 | 0.03908894 | 0.00115792 |
| 4 | 0 | 0.00182299 | 0.00180248 | 0.00155056 | 0.00116584 |
| 4 | 0.01 | 0.00315558 | 0.00313924 | 0.00287393 | 0.00116584 |

The Legendre columns optimize real drives in two degree-20 coefficient spaces. The tapered space multiplies the basis by $`x(1-x)`$, with $`x=t/T`$, and restores an orthonormal basis in the incident-energy norm. For zero cap, two terminal constraints are imposed directly. For a positive cap, the solver minimizes a one-parameter eigenvalue dual and verifies the gap against the recovered feasible drive. The dual certifies the finite matrix problem. Quadrature and basis refinement check the numerical approximation to the continuous problem.

The five-segment family takes its structure from CLEAR. We fix breaks at fractions 0, 0.15, 0.30, 0.70, 0.85 and 1 of the cycle and reoptimize all five real amplitudes for this signal objective and cap. The optimized amplitudes need not generate a steady-state plateau. The DRACHMA baseline uses the two-state inverse response construction with $`f(x)=\sin^3(\pi x)`$, normalized by incident energy. Its terminal occupancy is zero for both hypotheses at all positive caps as well. These are linear-model comparisons with specified input families. The original experiments use device calibration and different pulse benchmarks. [McClure et al., CLEAR](https://doi.org/10.1103/PhysRevApplied.5.011001) · [Jerger et al., DRACHMA](https://arxiv.org/abs/2406.04891), Eqs. (6)–(7) and Fig. 2B.

At exact reset the Legendre projection yields about 1.56–1.76 times the sine-cubed contrast, and the segmented comparator attains about 85–90% of the projected optimum across the three durations. For positive caps, the fixed sine-cubed family leaves the allowable residual unused. The cap-active comparisons against the reoptimized segments isolate the benefit of increasing the available drive space at matched time, energy and residual.

## Smooth pulse at comparable RMS bandwidth

A continuous envelope can still carry appreciable high-frequency energy. For drives vanishing at both endpoints, extend the pulse by zero and define its RMS angular bandwidth about the carrier from the Fourier energy density. By Plancherel, $`T\Omega_{\rm rms}=\|v'\|_2/\|v\|_2`$, where $`v(x)=\sqrt{T/N}\,u(Tx)`$. At exact reset the degree-20 tapered design retains more than 98% of the Legendre contrast at all three durations, using a dimensionless slope of about 34–39. The sine-cubed drive uses about 9.

A simpler exact-reset pulse improves on the sine-cubed profile at comparable RMS bandwidth. Apply the same two-pole inverse to the fixed response

```math
f(x)=[x(1-x)]^3\left[1-\frac{11}{20}(2x-1)^2+\frac{3}{20}(2x-1)^4\right].
```

The response and its first two derivatives vanish at the boundaries, so the cavity resets and the drive vanishes at both endpoints. Normalize the resulting drive by its incident energy. The coefficients are fixed across the comparisons.

| $`\kappa T`$ | Polynomial $`C`$ | Polynomial $`T\Omega_{\rm rms}`$ | Sine cubed $`T\Omega_{\rm rms}`$ | Relative gain in $`D`$ |
| ---: | ---: | ---: | ---: | ---: |
| 0.1 | 0.00120989 | 8.99141 | 8.99643 | 6.05% |
| 1 | 0.00122851 | 9.01788 | 9.02106 | 6.10% |
| 4 | 0.00122822 | 8.58503 | 8.61171 | 5.35% |

In the short-time limit, evaluating $`\|f\|_2^2/\|f''\|_2^2`$ and $`\|f'''\|_2^2/\|f''\|_2^2`$ gives contrast $`56521/46723356`$ and squared dimensionless bandwidth $`5522110/68309`$ for the polynomial. The sine-cubed values are $`1/(9\pi^4)`$ and $`41\pi^2/5`$, respectively. The polynomial therefore gives about 6.05% more contrast at slightly smaller RMS bandwidth in that limit. The hard-cutoff spectrum and the response to specific electronics filters remain outside this comparison.

## Reproduce the checks

Run from the repository root using Python 3.10 or newer.

```sh
python -m pip install -r code/requirements.txt
python code/verify_frontier.py --self-test
python code/verify_frontier.py
```

The default run prints CSV with the achieved contrast, residual, projected dual gap and photon fraction for every design. The RMS slope column is defined for the two smooth response shapes and the tapered basis. At exact reset, reported residuals close to zero are floating-point null-space errors. Specify absolute caps in mean photons and durations in the units used for the rates.

```sh
python code/verify_frontier.py --kappa 1 --chi 0.8 --duration 0.1 1 4 \
  --photons 1 --epsilon 0 0.0001 0.01 --degree 24 --order 80
```

The self-test checks the three short-time coefficients, feasibility at active and inactive caps, an eigenvalue crossing in the dual, a very small positive cap, basis and quadrature refinement, and the fixed polynomial’s RMS-bandwidth comparison.
