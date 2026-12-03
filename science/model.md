# Incident photons, output contrast, and residual photons

Consider a qubit held in either of its two dispersive eigenstates during a readout window of duration $`T`$. The observed resonator has one loss port with energy decay rate $`\kappa>0`$. Both hypotheses start in vacuum. In a rotating frame midway between the two resonator frequencies, the frequency shifts are $`\pm\chi`$, with $`\chi\ne0`$.

The same incident coherent envelope $`u\in L^2(0,T;\mathbb C)`$ is sent under either hypothesis. We use photon-flux units and the input-output sign convention

```math
\dot\alpha_\pm=-(\kappa/2\pm i\chi)\alpha_\pm
  +\sqrt\kappa\,u,\qquad
\alpha_\pm(0)=0,\qquad s_\pm=u-\sqrt\kappa\,\alpha_\pm.
```

The drive and the complete observation end at $`T`$. The three quantities are

| Quantity | Definition | Operational role |
| --- | --- | --- |
| Incident photons | $`\int_0^T \lvert u(t)\rvert^2\,dt\le N`$ | Charges the entire pulse, including depletion segments |
| Terminal photons | $`\max_\pm \lvert\alpha_\pm(T)\rvert^2\le\varepsilon`$ | A single cap for either qubit value |
| Contrast | $`D=\int_0^T\lvert s_+(t)-s_-(t)\rvert^2\,dt`$ | Squared field separation on the observed interval |

Future ringdown contributes zero to $`D`$. The prompt reflection $`u`$ cancels between the hypotheses. The output conditional on either eigenstate is a continuous-mode coherent state, so the squared overlap is $`\exp(-D)`$. For equal priors the optimum binary receiver has error

```math
P_{\rm e}=\frac{1-\sqrt{1-\exp(-D)}}{2}.
```

One can pass the entire field difference into a normalized temporal mode. For a real envelope at the midpoint frequency, the difference has one quadrature, and a matched homodyne readout also has monotonic error in $`D`$ in the ideal white-noise model. The contrast ratios here translate directly to incident-photon ratios when the terminal constraint scales with the specified photon budget. Assignment-error probabilities follow the receiver law.

This is a linear, coherent-probe benchmark at fixed $`\kappa`$, $`\chi`$, and $`N`$. Kerr shifts, qubit jumps, amplifier imperfections and incident flux bounds would add device parameters. For the present model, the convolution and Cauchy–Schwarz give $`|\alpha_\pm(t)|^2\le\kappa NT`$ uniformly over eligible drives. Fixed contrast as $`T`$ shrinks would require increasing $`N`$, so the fixed-budget short-time predictions do not provide a hardware speed at a prescribed fidelity. [Bandwidth](bandwidth.md) and [coherent carryover](carryover.md) give two changes of the interface with explicit consequences.
