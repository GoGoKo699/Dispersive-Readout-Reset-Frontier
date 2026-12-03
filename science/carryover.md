# Readout with unknown coherent carryover

The [vacuum-start frontier](frontier.md) gives a factor of 16 in short-time contrast when the terminal residual cap is relaxed to its intermediate regime. That gain changes if the receiver must reject an arbitrary initial coherent field left by earlier rounds. Here we compute the sharp constants for a receiver that discards both possible ringdown modes. The drive remains independent of the unknown qubit state.

## Rejecting the initial field

Use the single-port [resonator model](model.md) with $`a=\kappa/2`$, $`\kappa>0`$, $`\chi\ne0`$, and incident coherent pulse budget $`N>0`$. For initial coherent amplitude $`z_\pm`$ on the two qubit branches, the cavity displacement relative to a vacuum start is $`z_\pm e^{-(a\pm i\chi)t}`$. The terms it adds to the outgoing field on $`[0,T]`$ belong to the linear span of those two decay modes.

Let $`P_T`$ be the orthogonal projection onto the complement of that span in $`L^2(0,T;\mathbb C)`$. The receiver retains the field projected onto those orthogonal temporal modes. In particular the drive-induced contrast of the retained field is

```math
\mathcal D_{\mathrm{proj}}
 = \kappa\left\|P_T(\alpha_+-\alpha_-)\right\|_2^2,
```

where $`\alpha_\pm`$ here are the **vacuum-start** responses. The projected coherent-state amplitudes are independent of $`z_\pm`$. Their difference occupies a single known temporal mode, so retaining that mode suffices to attain the displayed contrast. Thus this receiver is immune to any coherent initial displacement. The optimization below constrains the terminal **drive-induced** amplitudes in the vacuum-start model, $`\max_\pm|\alpha_\pm(T)|^2\le\varepsilon`$. The total terminal amplitude in the presence of carryover also includes the separate contribution $`z_\pm e^{-(a\pm i\chi)T}`$.

The field being suppressed is on the same scale as the readout signal near the lower residual crossover. For $`|z_\pm|^2\le\varepsilon`$ its contribution to either branch has squared norm at most $`\varepsilon(1-e^{-\kappa T})`$. This can match the order of $`\kappa^2\chi^2NT^4`$ at $`\varepsilon\asymp\kappa\chi^2NT^3`$, even though the occupation itself is small.

## Short-time constants

Take $`T\to0`$ at fixed $`\kappa`$ and $`\chi`$. The limits below allow the cap to vary with $`T`$. Write $`\beta_1=4.7300407449\ldots`$ for the first positive solution of $`\cos\beta\cosh\beta=1`$. Under the same incident budget and admissible drives as in the vacuum-start frontier, the optimal contrast with the projected receiver satisfies

```math
\lim \frac{\mathcal D_{\mathrm{proj,opt}}}
 {4\kappa^2\chi^2NT^4}
 =
 \begin{cases}
 (2\pi)^{-4},& \varepsilon/(\kappa\chi^2NT^3)\to0,\\[2pt]
 (2\pi)^{-4},& \varepsilon/(\kappa\chi^2NT^3)\to\infty,\
                   \varepsilon/(\kappa NT)\to0,\\[2pt]
 \beta_1^{-4},& \varepsilon/(\kappa NT)\to\infty.
 \end{cases}
```

The strict and intermediate cap regimes give the same leading contrast for this receiver. The loose-cap contrast is larger by $`(2\pi/\beta_1)^4\simeq 3.11`$ in the short-time limit.

## Proof

Use $`s=t/T`$ and write the vacuum-start branch difference as $`\alpha_+-\alpha_-=-2i\chi\sqrt\kappa\,y`$. Set $`y(Ts)=\sqrt N\,T^{3/2} f(s)`$. The initial conditions and incident budget give

```math
 f(0)=f'(0)=0, \qquad
 \big\|f''+\kappa T f'+(a^2+\chi^2)T^2 f\big\|_{L^2(0,1)}^2\le1.
```

The average of the two terminal occupations is a lower bound on their maximum. Consequently every allowed complex drive satisfies

```math
 |f'(1)+aTf(1)|^2+\chi^2T^2|f(1)|^2
 \le \frac{\varepsilon}{\kappa NT}.
```

Equality between the maximum and average holds for real $`f`$.

After time dilation, the discarded subspace has basis

```math
 e^{-aTs}\cos(\chi Ts),\qquad
 e^{-aTs}\frac{\sin(\chi Ts)}{\chi T}.
```

These vectors converge in $`L^2(0,1)`$ to $`1,s`$, whose Gram matrix is invertible. The projector formula in terms of the basis and its Gram matrix therefore gives convergence in operator norm. Denote the limit of the retained-field projector by $`P`$, the projection perpendicular to the affine functions. The normalized signal objective is $`\|P f\|_2^2`$ in the limit.

The two initial traces give $`\|f\|_2+\|f'\|_2\le C\|f''\|_2`$ with a constant independent of $`T`$. The normalized energy bound then gives $`\|f''\|_2\le 1+O(T)`$. A near-optimal sequence is bounded in $`H^2(0,1)`$, hence has a subsequence converging strongly in $`L^2`$ and weakly in $`H^2`$. The endpoint traces are continuous linear functionals on $`H^2`$. The limiting terminal conditions are $`f(1)=f'(1)=0`$ in the strict regime and $`f'(1)=0`$ in the intermediate regime. The loose regime imposes no limiting terminal condition. Lower semicontinuity of the energy and convergence of the projector give upper bounds from the corresponding limiting variational problems.

Write $`h=P f`$. Every $`h\in H^2(0,1)`$ perpendicular to the affine functions reconstructs an initially clamped $`f`$ as $`f(s)=h(s)-h(0)-s h'(0)`$. Subtracting the affine term preserves $`\|f''\|_2^2=\|h''\|_2^2`$. Maximizing $`\|h\|_2^2`$ with unit energy is equivalent to minimizing the Rayleigh quotient $`\|h''\|_2^2/\|h\|_2^2`$. The intermediate condition is $`h'(1)=h'(0)`$. The strict regime adds $`h(1)-h(0)=h'(0)`$.

**Loose cap.** The variational equation on the orthogonal complement of the affine functions also holds on all $`H^2`$ test functions, since both its forms vanish on affine tests. Integration by parts gives the free–free beam equation $`h''''=\beta^4 h`$ with $`h''=h'''=0`$ at each end. These conditions yield the determinant equation $`\cos\beta\cosh\beta=1`$. The affine zero modes have been removed. On $`(0,\pi/2)`$, the product decreases from one since $`\tan\beta>\tanh\beta`$. The product is nonpositive on $`[\pi/2,3\pi/2]`$, then increases strictly to a value greater than one at $`2\pi`$. Its first positive root is $`\beta_1`$.

**Intermediate cap.** Reflection about $`s=1/2`$ splits the forms and constraints into even and odd parts. For an even function the derivative condition implies $`h'(0)=h'(1)=0`$. The cosine expansion with these traces and zero mean has first allowed term $`\cos(2\pi s)`$. Parseval's identity on this Neumann basis gives $`\|h''\|_2^2\ge (2\pi)^4\|h\|_2^2`$, with equality for that mode. An odd function about the midpoint automatically satisfies $`h'(1)=h'(0)`$. Its minimum is the first positive odd free–free beam eigenvalue, after removing the affine odd mode. Setting $`b=\beta/2`$, the odd general solution is $`A\sinh[\beta(s-1/2)]+B\sin[\beta(s-1/2)]`$. The conditions $`h''(1)=h'''(1)=0`$ give $`\sin b\cosh b-\cos b\sinh b=0`$. The first positive root lies above $`\pi`$, since $`\tan b>\tanh b`$ for $`0<b<\pi/2`$, the tangent is nonpositive for $`\pi/2<b\le\pi`$, and the determinant is nonzero at $`\pi/2`$. The odd minimum therefore has $`\beta>2\pi`$. The full minimum is the even one.

**Strict cap and attainability.** The intermediate optimizer $`h(s)=\cos(2\pi s)`$ reconstructs $`f(s)=\cos(2\pi s)-1`$, which already has $`f(1)=f'(1)=0`$. Thus the strict regime has the same limiting minimum. Rescaling this real test function to unit energy at each $`T`$ leaves the terminal amplitudes exactly zero. For the loose regime, use the real first free–free eigenfunction and subtract its initial affine term. Its normalized endpoint traces are bounded, so the corresponding pulse obeys any cap with $`\varepsilon/(\kappa NT)\to\infty`$ for sufficiently small $`T`$. Normalization and convergence of the output projector give the matching limiting contrasts.
