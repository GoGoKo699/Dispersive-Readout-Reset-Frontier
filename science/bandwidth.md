# Finite-bandwidth drive

The [single-resonator model](model.md) charges the pulse at the cavity port. A finite rise time changes the short-duration law when the photon budget applies upstream of the drive electronics. The command envelope $`v`$ reaches the cavity through a single-pole actuator with angular bandwidth $`b>0`$ and initial output $`u(0)=0`$.

```math
\dot u+b u=bv,\qquad \int_0^T |v(t)|^2\,dt\leq N.
```

The cavity starts in vacuum and the receiver uses the cavity output through time $`T`$. Retain the linear dispersive dynamics, the same command for both qubit states, and the worst-case terminal cavity cap $`\max_\pm|\alpha_\pm(T)|^2\leq\varepsilon`$. The actuator is a deterministic filter on the coherent envelope. Its rejected output does not enter the receiver record.

The exact charge in terms of the drive at the cavity port is

```math
\int_0^T |v|^2\,dt
=\int_0^T |u|^2\,dt+\frac{1}{b^2}\int_0^T|\dot u|^2\,dt
 +\frac{|u(T)|^2}{b}.
```

This follows by expanding $`v=u+\dot u/b`$ and using $`u(0)=0`$. The same numerical budget at the actuator therefore implies the bare-port budget in the [frontier](frontier.md).

## Exact reduced problem

Write $`\gamma=\kappa/2`$, $`a=\gamma^2+\chi^2`$, and $`L=\partial_t^2+\kappa\partial_t+a`$. As for the bare port, use the difference coordinate $`\alpha_+-\alpha_-=-2i\chi\sqrt{\kappa}\,y`$. Then

```math
Ly=u,\qquad
\alpha_\pm=\sqrt{\kappa}\,[\dot y+(\gamma\mp i\chi)y],
\qquad
(\partial_t+b)Ly=bv,
\qquad
y(0)=\dot y(0)=\ddot y(0)=0 .
```

The last initial condition follows from $`u(0)=0`$. For $`x=t/T`$ and $`y(t)=b\sqrt{N}\,T^{5/2}f(x)`$, introduce

```math
L_T=\partial_x^2+\kappa T\partial_x+aT^2,\qquad
A_T=(\partial_x+bT)L_T .
```

On the interval $`[0,1]`$, the contrast and command constraints become

```math
D=4\kappa^2\chi^2 b^2 N T^6\int_0^1 |f|^2\,dx,
\qquad
\int_0^1|A_T f|^2\,dx\leq 1,\qquad
f(0)=f'(0)=f''(0)=0.
```

For a real $`f`$, the remaining constraint is

```math
|f'(1)+\gamma T f(1)|^2+\chi^2T^2|f(1)|^2
\leq \frac{\varepsilon}{\kappa b^2 N T^3}.
```

For a complex $`f`$, the left side is the average of the two scaled terminal photon populations and hence is bounded by their maximum. The two-constraint real reduction from the [frontier](frontier.md) applies with command energy $`\|A_T f\|_2^2`$. In the real span of the real and imaginary parts, only energy and this averaged terminal population constrain the positive semidefinite quadratic lift. A rank-one optimizer in that span gives a feasible real drive with at least the original contrast. If exact actuator termination is required, the same argument applies on the linear subspace $`(L_T f)(1)=0`$.

These equations give an exact finite-time prescription. Choose the maximizing $`f`$ in the energy and endpoint problem and send $`v(t)=\sqrt{N/T}\,(A_T f)(t/T)`$. The receiver can use the matched temporal mode of the resulting output difference.

## Short-cycle contrast and residual scales

Fix $`\kappa>0`$, $`|\chi|>0`$, $`b>0`$, and $`N>0`$ as $`T\to0`$. The two cavity scales under the upstream budget are

```math
\kappa b^2 N T^3 \quad\text{for the common field},\qquad
\kappa \chi^2 b^2 N T^5 \quad\text{for the differential field}.
```

For each row below, the leading coefficient of $`4\kappa^2\chi^2b^2NT^6`$ is the maximum of $`\int_0^1 f^2`$ subject to $`\int_0^1 |f'''|^2\leq1`$, the three initial conditions above, and the indicated terminal conditions. The values shown are numerical estimates from orthonormal shifted Legendre polynomials for $`f'''`$, integrated three times with the prescribed initial conditions.

| Order of the residual cap | Limiting cavity conditions | Actuator output at cutoff unrestricted | Actuator output zero at cutoff |
| --- | --- | ---: | ---: |
| $`\varepsilon\ll\kappa\chi^2 b^2NT^5`$ | $`f(1)=f'(1)=0`$ | 0.0000275987142 | 0.0000162525230 |
| $`\kappa\chi^2 b^2NT^5\ll\varepsilon\ll\kappa b^2NT^3`$ | $`f'(1)=0`$ | 0.0010401614733 | 0.0005508214779 |
| $`\kappa b^2NT^3\ll\varepsilon`$ | Free | 0.0082468063390 | 0.0043142712346 |

The zero-actuator column adds $`f''(1)=0`$ to the limiting conditions. At the lower crossover $`\varepsilon=\kappa\chi^2 b^2NT^5\tau^2`$, the limiting conditions are $`f'(1)=0`$ and $`|f(1)|\leq\tau`$. At the upper crossover $`\varepsilon=\kappa b^2NT^3\sigma^2`$ with $`\sigma>0`$, the limiting condition is $`|f'(1)|\leq\sigma`$.

To verify the limit, the three initial conditions give $`\|f\|_{H^3}\leq C\|f'''\|_2`$ by successive integration. All lower derivative terms of $`A_T f`$ are $`O(T)\|f'''\|_2`$. Thus the normalized optimizers stay bounded in $`H^3`$, and a subsequence converges strongly in $`L^2`$ with convergent endpoint values through the second derivative. Weak lower semicontinuity supplies the limiting energy bound, and the endpoint inequalities give the listed limiting conditions.

For the matching lower bound, start with any admissible limiting profile. At the lower crossover and in the intermediate regime, correct its derivative at $`1`$ by $`-\gamma T f(1)`$ while retaining its endpoint value. When exact actuator termination is imposed, correct the second derivative at $`1`$ so that $`(L_T f)(1)=0`$. Independent polynomial corrections to the terminal derivatives preserve the other endpoint jets and the three initial conditions. Their size in $`H^3`$ is $`O(T)`$. Amplitude rescaling can restore command energy, and a profile at a nonzero cap can first be scaled down to obtain a strict margin. A nonzero smooth profile supported in $`(0,1)`$ gives a positive coefficient even when both the cavity and actuator must reset. All six regimes therefore have a sharp $`T^6`$ exponent. The bare cavity-port model has exponent $`T^4`$ at fixed port photon number.

## Ending the drive

The cavity can be empty at $`T`$ while an actuator with $`u(T)\ne0`$ still drives it. If the upstream command is turned off then, the incident photons in the remaining actuator tail are

```math
N_{\mathrm{tail}}
=\frac{|u(T)|^2}{2b}
=\frac{bNT}{2}\,\big|(L_T f)(1)\big|^2 .
```

Thus a separate tolerance on the tail is naturally measured in units of $`bNT`$. For a cycle that ends with both systems empty and no later drive, impose $`u(T)=0`$ along with exact cavity reset. This changes the leading coefficient, as the table shows.

The power laws hold for the stated one-pole envelope model at fixed parameters, while $`bT`$, $`\kappa T`$, and $`|\chi|T`$ are small. They quantify a distinction between charge at the command and at the cavity port. A hardware prediction also needs a measured transfer function and a regime in which the linear dispersive cavity model remains valid.
