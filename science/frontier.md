# The exact finite-time frontier

The [incident-photon and residual-photon constraints](model.md) define a joint problem over all coherent envelopes. A second-order change of variable turns the output difference into the waveform being optimized. A real envelope attains the optimum even when both incident quadratures are available.

## Reduce the cavity dynamics

Write $`\gamma=\kappa/2`$, $`q=\gamma^2+\chi^2`$, and $`L=\partial_t^2+\kappa\partial_t+q`$. For any incident drive $`u`$, solve $`Ly=u`$ with $`y(0)=y'(0)=0`$. Conversely, any such $`y\in H^2(0,T;\mathbb C)`$ defines an allowed drive. Factoring $`L`$ gives

```math
\alpha_\pm=\sqrt\kappa\,[y'+(\gamma\mp i\chi)y],
\qquad D=4\kappa^2\chi^2\int_0^T |y|^2\,dt.
```

The energy constraint is $`\|Ly\|_2^2\le N`$. Exact terminal vacuum in both branches is equivalent to $`y(T)=y'(T)=0`$. In this case the second-order transfer inverse is the same device-level construction used in [derivative-shaped pulses](../references/RELATED_WORK.md). The optimization here selects an envelope and supplies a converse.

## A single quadrature attains the optimum

Write $`y=a+ib`$, where $`a,b`$ are real. Define the real quadratic form $`Q(f)=\kappa[(f'(T)+\gamma f(T))^2+\chi^2 f(T)^2]`$. The mean of the two terminal occupancies of $`y`$ is $`Q(a)+Q(b)`$, which is bounded by the larger occupancy. Both occupancies of a real envelope equal its $`Q`$.

Use a real coordinate basis for the span of $`a,b`$, and let $`x,z`$ be their coordinate vectors. The signal, energy, and averaged residual are linear functions of the positive semidefinite matrix $`xx^{\mathsf T}+zz^{\mathsf T}`$. Maximize the signal over positive semidefinite matrices on this span with the two resource inequalities. The feasible set is compact because the energy form is positive definite. An optimum occurs at an extreme point. A rank-two point has a three-dimensional space of symmetric perturbations on its range. The two resource forms have a common null perturbation in that space. Sufficiently small perturbations of both signs preserve positivity and both resource values, so a rank-two point cannot be extreme. A rank-one optimum gives a real envelope with at least the original contrast and both terminal occupancies within the cap. The zero matrix is available for zero contrast.

## The scalar spectral problem

Put $`s=t/T`$, $`y=\sqrt{N}T^{3/2}f(s)`$ and $`r=\varepsilon/(\kappa NT)`$. Define $`L_T f=f''+\kappa T f'+qT^2f`$, with derivatives now in $`s`$. Let $`P`$ and $`B`$ denote the quadratic forms below on real $`H^2(0,1)`$ functions satisfying $`f(0)=f'(0)=0`$.

```math
\begin{aligned}
P(f)&=\int_0^1 f(s)^2\,ds,\\
B(f)&=[f'(1)+\gamma T f(1)]^2+\chi^2T^2 f(1)^2,\\
\frac{D_{\rm opt}}{4\kappa^2\chi^2 NT^4}
  &=\max\{P(f):\|L_T f\|_2^2\le1,\ B(f)\le r\}.
\end{aligned}
```

This maximum exists. The initial-value equation makes the energy norm $`\|L_T f\|_2`$ equivalent to the $`H^2`$ norm for fixed $`T`$. The interval embedding into $`L^2`$ is compact and both terminal traces are bounded linear maps. In the real energy inner product, $`P`$ and $`B`$ define a compact positive operator and a positive operator of rank at most two, respectively.

For positive $`r`$, the exact value is a one-variable minimum,

```math
\min_{\mu\ge0}\bigl[\mu r+\lambda_{\max}(P-\mu B)\bigr].
```

Here the largest eigenvalue uses the energy inner product. The Rayleigh inequality gives the upper bound for each $`\mu`$. The eigenvalue stays bounded below by a positive signal on the kernel of $`B`$, so the minimum is attained when $`r>0`$. For $`\mu>0`$, the left and right slopes of the eigenvalue are the negatives of the largest and smallest $`B`$ values on the normalized top eigenspace. This follows by evaluating perturbed Rayleigh quotients on that eigenspace and taking limits of their maximizing vectors. At an interior minimizer the normalized real eigenspace admits a vector with $`B(f)=r`$. At a boundary minimizer $`\mu=0`$ it admits one with $`B(f)\le r`$. The corresponding drive attains the upper bound, including at an eigenvalue crossing.

To compute a top eigenfunction with eigenvalue $`\lambda`$, set $`g=L_T f`$. It solves $`\lambda L_T^*g=f`$ on the interval, where $`L_T^*=\partial_s^2-\kappa T\partial_s+qT^2`$. In addition to the initial conditions, the weak Rayleigh equation gives

```math
\begin{aligned}
0&=\lambda g(1)+\mu w,\\
0&=\lambda[\kappa T g(1)-g'(1)]
    +\mu[\gamma T w+\chi^2T^2 f(1)],\\
w&=f'(1)+\gamma T f(1).
\end{aligned}
```

At $`r=0`$ restrict directly to clamped functions at both endpoints. In physical time, the optimum is $`4\kappa^2\chi^2N/\lambda_1`$, where $`\lambda_1`$ is the lowest eigenvalue of $`L^*L`$ on the clamped domain. For a real top mode in the scaled formulation, apply the normalized drive $`u(t)=\sqrt{N/T}\,(L_T f)(t/T)`$. Each run uses one pulse shared by the two hypotheses and the receiver reads only the field in that run's window.

The [short-time consequences](short-time.md) evaluate the leading coefficient and the two crossover scales. The [benchmarks](benchmarks.md) use the original convolution to check the result and compare finite-time waveforms.
