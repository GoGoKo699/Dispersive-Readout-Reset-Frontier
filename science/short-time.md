# Two residual-photon scales

At fixed $`\kappa>0`$, $`\chi\ne0`$, and incident budget $`N>0`$, let the pulse duration $`T`$ tend to zero. The two terminal variables in the [finite-time frontier](frontier.md) are the common and differential parts of the cavity field. Their natural photon scales differ by $`\chi^2 T^2`$.

```math
E_{\rm common}=\kappa NT,
\qquad E_{\rm diff}=\kappa\chi^2NT^3.
```

Write $`C(T,\varepsilon)=D_{\rm opt}/(4\kappa^2\chi^2NT^4)`$. In the table, $`a\ll b`$ means $`a/b\to0`$ in the joint short-time limit. The initial traces $`f(0)=f'(0)=0`$ apply throughout.

| Residual regime | Terminal conditions on the limiting mode at $`s=1`$ | Limit of $`C(T,\varepsilon)`$ |
| --- | --- | --- |
| $`\varepsilon\ll E_{\rm diff}`$ | $`f=f'=0`$ | $`\beta_{\rm s}^{-4}\approx0.00199775`$ |
| $`E_{\rm diff}\ll\varepsilon\ll E_{\rm common}`$ | $`f'=f'''=0`$ | $`16\beta_{\rm s}^{-4}\approx0.03196395`$ |
| $`E_{\rm common}\ll\varepsilon`$ | $`f''=f'''=0`$ | $`\beta_{\rm f}^{-4}\approx0.08089068`$ |

Here $`\beta_{\rm s}\approx4.73004`$ is the first positive clamped–clamped root and $`\beta_{\rm f}\approx1.87510`$ is the first clamped–free root. The middle cap permits the differential endpoint field while still suppressing the common component. This makes the leading contrast **16 times** the exact-reset contrast at the same incident budget and pulse duration. A loose cap gives **40.49 times** the exact-reset contrast. At a fixed positive $`\varepsilon`$, only the loose-cap limit applies as $`T\to0`$.

## Compactness and recovery

Use the initially clamped space and the scaled energy form $`\|L_T f\|_2^2`$ from the [frontier](frontier.md). Both $`\|f'\|_2`$ and $`\|f\|_2`$ are bounded by a fixed multiple of $`\|f''\|_2`$, by integration from the initial conditions. The energy form thus converges uniformly relative to $`\|f''\|_2^2`$ and gives a uniform $`H^2`$ bound as $`T\to0`$. Feasible sequences have weakly convergent subsequences, strongly convergent in $`L^2`$. Terminal traces converge, and the limiting curvature norm is at most one. The residual constraint separately bounds the two terms

```math
[f'(1)+\gamma T f(1)]^2+\chi^2T^2 f(1)^2
\le\frac{\varepsilon}{E_{\rm common}}.
```

The strict-scale limit forces both traces to zero. The intermediate limit forces $`f'(1)=0`$ with arbitrary $`f(1)`$. The loose limit has neither essential terminal constraint. This gives all three limiting upper bounds.

To attain the strict and loose limits, insert the respective limiting mode and normalize in the true energy norm. The strict mode already empties the cavity, and the loose mode has endpoint cost bounded by a constant times $`E_{\rm common}`$. In the intermediate regime let $`f_0`$ be a unit-curvature mode with $`f_0'(1)=0`$. Replace it by

```math
f_T(s)=f_0(s)-\gamma T f_0(1)s^2(s-1).
```

The correction has zero initial traces and zero terminal value. Its terminal derivative cancels the finite-time common field exactly. Normalizing $`f_T`$ in the true energy norm preserves the cancellation and leaves terminal cost of order $`E_{\rm diff}`$, within the intermediate cap for small $`T`$. The waveform tends to $`f_0`$ in $`H^2`$.

## The three eigenmodes

The Rayleigh problem maximizes $`\int_0^1 f^2`$ under $`\int_0^1(f'')^2\le1`$. Its Euler equation is $`f''''=\beta^4 f`$. Integrating the first variation gives the natural conditions in the table for the traces allowed to vary. The clamped start selects linear combinations of $`\cosh(\beta s)-\cos(\beta s)`$ and $`\sinh(\beta s)-\sin(\beta s)`$.

- Clamping the other endpoint gives $`\cos\beta\cosh\beta=1`$.
- Constraining its derivative and leaving its value free gives $`\tan\beta=-\tanh\beta`$. The first root lies in $`(\pi/2,\pi)`$.
- Leaving both traces free gives $`\cos\beta\cosh\beta=-1`$.

For the middle root $`b`$, the double-angle identities give $`\cos(2b)\cosh(2b)=1`$. Since $`2b`$ lies in $`(\pi,2\pi)`$, it is the first positive clamped–clamped root. Its Rayleigh value $`b^{-4}`$ is exactly 16 times the clamped–clamped value.

## The two crossover profiles

At $`\varepsilon/E_{\rm diff}\to\tau^2`$ for fixed $`0<\tau<\infty`$, the limiting curvature problem has $`f'(1)=0`$ and $`\lvert f(1)\rvert\le\tau`$. At $`\varepsilon/E_{\rm common}\to\sigma^2`$ for fixed $`0<\sigma<\infty`$, the only additional trace condition is $`\lvert f'(1)\rvert\le\sigma`$. The compactness argument passes these constraints to the limit. For recovery, first scale the target waveform slightly to leave strict slack. In the inner profile also add the common-field correction. Normalize only if necessary to meet the true energy bound. Taking the slack to zero gives the boundary value of each profile.

Both profiles reduce to the scalar spectral minimum in the [frontier](frontier.md), now with a single squared trace form in the energy product of curvatures. In the inner problem the derivative constraint is imposed on the space itself. Each profile saturates when its bound admits the optimum mode of the adjacent higher plateau. To reproduce the analytic constants independently of the Euler equation, see the [direct cavity benchmarks](benchmarks.md).
