# Verification

Run these commands at the repository root with Python 3.10 or newer.

```sh
python -m pip install -r code/requirements.txt
python code/verify_frontier.py --self-test
python code/verify_extensions.py
python code/verify_frontier.py
```

| Check | Expected result |
| --- | --- |
| Bare-port self-test | Checks primal feasibility, the finite-matrix spectral bound including an eigenvalue crossing, and short-time constants near 0.00199775, 0.03196395, and 0.08089068. |
| Extensions | Checks six one-pole limits, convergence of finite-duration Galerkin values for representative parameters, and the projected constants near 0.000641624, 0.000641624, and 0.00199775. |
| Baseline sweep | Prints incident-normalized output contrasts and attained terminal occupancies. The fixed smooth polynomial improves the corresponding sine-cubed contrast at all three default durations. |

The two scripts compute different problems. `verify_frontier.py` projects the physical drive-to-output and terminal maps into finite pulse spaces using quadrature. `verify_extensions.py` builds the higher-order or projected Rayleigh forms from initially clamped Legendre antiderivatives. The [benchmark account](../science/benchmarks.md) lists the resource choices and sampled numerical results. The [analytic routes](../science/README.md) establish the infinite-dimensional optima and limiting claims.
