# From circuit QED to a readout and reset frontier

A qubit changes the frequency of a readout resonator. A microwave pulse turns
that frequency difference into two outgoing field trajectories. For repeated
readout, the trajectory must acquire enough separation before the sampling
window closes, while the field left in the resonator must be small enough for
the next operation. The [model](../science/model.md) defines these two quantities
and charges the entire interval for both measurement and active depletion.

The educational anchor is Alexandre Blais, Arne L. Grimsmo, S. M. Girvin, and
Andreas Wallraff, *Circuit quantum electrodynamics*, **Reviews of Modern Physics
93**, 025005 (2021), published 19 May 2021. Section and equation numbers below
refer to the journal version. [Journal record](https://doi.org/10.1103/RevModPhys.93.025005) ·
[Author-hosted journal PDF](https://www.physique.usherbrooke.ca/blais/wp-content/uploads/2021/11/119_CQED_RMP.pdf)

## Targeted reading

| Read in Blais et al. | Bring to this project |
|---|---|
| §III.C and §V.C.1, Eqs. (109)–(111) | The effective dispersive Hamiltonian shifts the cavity resonance according to the qubit state. Equation (111) gives the two driven, damped cavity equations. |
| §IV.B, Eqs. (74) and (77), and Appendix C | The same port supplies a coherent input and carries the emitted field. Its coupling gives the field decay term and the input–output relation. |
| §IV.F, Eq. (86) | The incident coherent amplitude determines the drive term. Tracking its normalization makes incident photons the pulse resource. |
| §§V.A–B and §V.C.2, Eq. (116) | Microwave quadratures carry a time-dependent separation. Weighting the record by that separation makes use of the full acquired interval. |

The [30-milestone map](MILESTONES.md) follows the chain from conditional cavity
dynamics to a sharp constrained optimum. The review supplies the physical
model and measurement vocabulary. The source-to-project steps below give the
endpoint constraints and the short-time geometry needed to read the
[finite-time proof](../science/frontier.md) and the [asymptotic proof](../science/short-time.md).

## Notation and resource translation

| Review notation | Project notation and meaning |
|---|---|
| Excited and ground cavity amplitudes | $`\alpha_+`$ and $`\alpha_-`$, each conditioned on a fixed qubit hypothesis. |
| Cavity-drive detuning $`\delta_r`$ and shifts $`\pm\chi`$ | The carrier is at the midpoint, $`\delta_r=0`$. A stable reference defines the phase of the drive envelope. |
| Linewidth $`\kappa`$ | $`\kappa`$ is the photon decay rate. The complex field amplitude decays at $`\gamma=\kappa/2`$. |
| Coherent input $`\beta(t)`$ and Hamiltonian drive $`\varepsilon(t)`$ | Absorb the carrier phase into $`u(t)`$ and read $`-i\varepsilon(t)=\sqrt{\kappa}\,u(t)`$ in Eq. (111). The incident photon number is $`\int_0^T \lvert u(t)\rvert^2\,dt`$. |
| Integrated measurement time $`\tau_m`$ | $`T`$ is the complete interval for the applied drive and the collected field, including any depletion segments. |
| Cavity coherent amplitude | $`\lvert\alpha_s(T)\rvert^2`$ is the terminal mean photon number for branch $`s`$. The project limits the larger branch to $`\varepsilon`$. |

The review describes measured quadrature separation and receiver-specific
fidelity. The project uses the squared distance $`D`$ between the full
coherent output waveforms on the collected interval. The common promptly
reflected pulse cancels when subtracting branches, up to a fixed port
phase. For ideal collected fields, their squared overlap is $`e^{-D}`$.
For equal priors the minimum error of an ideal quantum receiver follows
from the two-state Helstrom formula. Quadrature detection maps the same
waveform separation to a receiver-dependent error.

## From the cavity equations to constrained pulse design

Write both first-order response equations with their common input. A single
auxiliary trajectory $`y`$ represents both:

```math
u=Ly,qquad
L=\partial_t^2+\kappa\partial_t+\gamma^2+\chi^2,qquad
\alpha_\pm=\sqrt{\kappa}\,[y'+(\gamma\mp i\chi)y].
```

Set $`y(0)=y'(0)=0`$ to start in vacuum. The two output branches differ by a
multiple of $`y`$, so maintaining a nonzero trajectory increases
$`D=4\kappa^2\chi^2\int_0^T |y|^2`$. The actual drive costs
$`\int_0^T |Ly|^2`$. For a real $`y`$, the two terminal photon numbers agree.
Each is the sum of two squared terminal contributions,
$`\kappa[y'(T)+\gamma y(T)]^2`$ and $`\kappa\chi^2y(T)^2`$.
The first describes common displacement and the second the branch
separation at the cutoff. This is the extra information required to turn
the review's cavity response into an endpoint-constrained problem.

The [finite-time proof](../science/frontier.md) establishes that a real
trajectory attains the complex-envelope optimum. Once reduced to real
trajectories, the finite-time problem is spectral. In normalized time
$`x=t/T`$, the leading drive cost is the squared curvature of a function
$`f(x)`$ with $`f(0)=f'(0)=0`$. The permitted final position and slope
set the leading boundary conditions. The [short-time proof](../science/short-time.md)
explains how the physical endpoint constraint gives two successive
changes in those conditions.

## Worked example with exact depletion

Choose the real polynomial $`p(x)=x^2(1-x)^2`$. Its value and first
derivative vanish at both endpoints. Choose

```math
a=\kappa T,qquad b=(\gamma^2+\chi^2)T^2,qquad
E_p=\int_0^1 (p''+a p'+b p)^2\,dx,qquad
y(t)=\sqrt{N}\,T^{3/2}\frac{p(t/T)}{\sqrt{E_p}} .
```

Send $`u=Ly`$ through the port. Substitution gives incident photon number
exactly $`N`$ and both terminal cavity amplitudes zero. At intermediate
times, $`p`$ is positive, so the two emitted fields differ while the
receiver is collecting them. The polynomial integrals give

```math
E_p=\frac45+(a^2-2b)\frac{2}{105}+\frac{b^2}{630},
\qquad
D=\frac{4\kappa^2\chi^2 NT^4}{630 E_p}.
```

The first formula follows by integrating by parts using
$`\int_0^1 (p'')^2 dx=4/5`$, $`\int_0^1 (p')^2 dx=2/105`$ and
$`\int_0^1 p^2 dx=1/630`$. The normalized coefficient tends to
$`1/504`$, about $`99.3\%`$ of the sharp strict-reset coefficient.
For dimensionless parameters $`\kappa T=0.1`$, $`\chi T=0.08`$ and one
incident photon on average, the resulting squared field distance is
about $`5.08\times10^{-7}`$. The ideal equal-prior error is about
$`0.49964`$, making visible how weak the discrimination is for this
short interval even though the cavity finishes empty.

This example uses the bare one-port model and permits finite drive values
at the edges of the interval. For an upstream filter that charges the drive command, use
[Bandwidth](../science/bandwidth.md). For light that was already in the
cavity before the pulse, use [Carryover](../science/carryover.md).
