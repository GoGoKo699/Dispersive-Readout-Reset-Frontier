# Project understanding map

The **12 background milestones** connect the dispersive Hamiltonian, the
output field, and receiver statistics to the resource accounting of one
readout cycle. The **18 research milestones** follow the optimization from
the real-waveform reduction through both residual scales and their crossover
curves, then examine changes to the hardware and initial condition.

The [Blais bridge](BLAIS_BRIDGE.md) gives the selected source, section pointers,
notation translation and a worked pulse. The [scientific account](../science/README.md)
contains the exact statements and proofs.

| Phase | Milestones | Connection established |
|---|---|---|
| Background | [M01](#m01-the-dispersive-frequency-shift)–[M06](#m06-coherent-discrimination) | Conditional cavity dynamics become a discrimination signal in the outgoing field. |
| Background | [M07](#m07-reset-at-a-deadline)–[M12](#m12-the-complete-readout-cycle) | Residue, drive energy and finite-time observation define one operational problem. |
| Research | [M13](#m13-a-single-auxiliary-trajectory)–[M16](#m16-constructing-a-finite-time-optimizer) | The variational reduction gives a real pulse and a finite-time optimum. |
| Research | [M17](#m17-scaling-time-to-a-fixed-interval)–[M24](#m24-the-common-crossover) | Terminal traces give the three leading constants and the two crossover problems. |
| Research | [M25](#m25-the-upstream-command-cost)–[M30](#m30-the-frontier-as-a-design-rule) | Drive bandwidth, carryover and resource-matched comparisons place the frontier in context. |

## Background and preliminaries

### M01 The dispersive frequency shift

**Central question.** How can the qubit label change an oscillator's response without a qubit transition?

**Understanding target.** Explain how the dispersive term gives one fixed resonance per hypothesis and why a midpoint carrier gives equal and opposite detunings.

**Prerequisites.** None within this map.

**Conceptual connection.** The two unknown hypotheses become two linear dynamics with a shared control.

**Canonical sources.** [Blais reading guide](BLAIS_BRIDGE.md#targeted-reading) · [Readout model](../science/model.md).

### M02 A damped cavity amplitude

**Central question.** Which complex number describes the field in one cavity branch?

**Understanding target.** Relate the field amplitude to its two quadratures and its squared modulus to the mean intracavity photon number. Distinguish the damping rate of the amplitude from the decay rate of its squared modulus.

**Prerequisites.** [M01](#m01-the-dispersive-frequency-shift).

**Conceptual connection.** The state variable also gives the physically relevant residual at the end of the cycle.

**Canonical sources.** [Blais reading guide](BLAIS_BRIDGE.md#targeted-reading) · [Readout model](../science/model.md).

### M03 Driving through one port

**Central question.** How does an incident pulse enter the equation of motion?

**Understanding target.** Relate the incident envelope, its time-dependent flux, and the cavity drive term using the port coupling.

**Prerequisites.** [M02](#m02-a-damped-cavity-amplitude).

**Conceptual connection.** The pulse resource is the integral over the input line of its photon flux, including any later depletion drive.

**Canonical sources.** [Blais reading guide](BLAIS_BRIDGE.md#targeted-reading) · [Readout model](../science/model.md).

### M04 Building a causal response

**Central question.** How does one shared envelope determine two time traces?

**Understanding target.** Read the exponential convolution as a weighted sum of earlier drive values and use initial vacuum to eliminate any homogeneous term.

**Prerequisites.** [M01](#m01-the-dispersive-frequency-shift), [M02](#m02-a-damped-cavity-amplitude), [M03](#m03-driving-through-one-port).

**Conceptual connection.** Damping and detuning act over the lag from input to observation, which is the time variable used in the small-window expansion.

**Canonical sources.** [Readout model](../science/model.md).

### M05 The collected output field

**Central question.** Which part of the reflected field distinguishes the hypotheses?

**Understanding target.** Use the input–output relation to cancel the shared prompt reflection in the branch difference, and identify the collected field on the specified interval.

**Prerequisites.** [M03](#m03-driving-through-one-port), [M04](#m04-building-a-causal-response).

**Conceptual connection.** The intracavity separation contributes to the signal through the monitored port throughout the readout window.

**Canonical sources.** [Blais reading guide](BLAIS_BRIDGE.md#targeted-reading) · [Readout model](../science/model.md).

### M06 Coherent discrimination

**Central question.** What does a squared field distance mean for a receiver?

**Understanding target.** Relate the waveform distance to coherent-state overlap and to equal-prior minimum error for the ideal output receiver. Interpret integrated quadrature readout as a concrete receiver with its own error.

**Prerequisites.** [M05](#m05-the-collected-output-field).

**Conceptual connection.** Optimizing the waveform distance determines the ideal binary discrimination optimum under the stipulated resources.

**Canonical sources.** [Blais reading guide](BLAIS_BRIDGE.md#targeted-reading) · [Readout model](../science/model.md).

### M07 Reset at a deadline

**Central question.** What has to vanish to start the next cycle from vacuum?

**Understanding target.** Apply the cap to each conditional terminal occupancy and explain why observing only the present interval leaves subsequent ringdown outside the objective.

**Prerequisites.** [M02](#m02-a-damped-cavity-amplitude), [M05](#m05-the-collected-output-field).

**Conceptual connection.** A branch-independent depletion condition must account for both possible terminal displacements.

**Canonical sources.** [Readout model](../science/model.md).

### M08 Even and odd branch combinations

**Central question.** Why does a midpoint carrier simplify the endpoint problem?

**Understanding target.** Recombine the two conditional amplitudes into common and differential parts. Explain how real driving relates them by conjugation.

**Prerequisites.** [M01](#m01-the-dispersive-frequency-shift), [M04](#m04-building-a-causal-response), [M07](#m07-reset-at-a-deadline).

**Conceptual connection.** A real drive gives equal occupations and makes their common and differential contributions orthogonal as real quadratures.

**Canonical sources.** [Readout model](../science/model.md) · [Finite-time frontier](../science/frontier.md).

### M09 Quadratic objectives and costs

**Central question.** Why can one compare pulse shapes separately from their overall scale?

**Understanding target.** Recognize that scaling a pulse multiplies its energy, contrast, and each branch occupation by the same squared magnitude.

**Prerequisites.** [M03](#m03-driving-through-one-port), [M06](#m06-coherent-discrimination), [M07](#m07-reset-at-a-deadline).

**Conceptual connection.** A comparison between shapes requires evaluating each at an equal incident budget and honoring the same terminal cap.

**Canonical sources.** [Readout model](../science/model.md) · [Finite-time frontier](../science/frontier.md).

### M10 A derivative cost and terminal traces

**Central question.** How can a smooth trajectory encode the cost of a possibly rough input?

**Understanding target.** Relate a squared-integrable drive to a trajectory with two square-integrable weak derivatives and well-defined initial and terminal values and slopes.

**Prerequisites.** [M04](#m04-building-a-causal-response), [M08](#m08-even-and-odd-branch-combinations), [M09](#m09-quadratic-objectives-and-costs).

**Conceptual connection.** The trajectory space permits both exact endpoint equalities and optimization over arbitrary square-integrable envelopes.

**Canonical sources.** [Finite-time frontier](../science/frontier.md).

### M11 Modes from a Rayleigh quotient

**Central question.** How does a quadratic optimization select a waveform?

**Understanding target.** Recognize the maximal signal per squared drive norm as a largest-mode problem when the admissible pulses form a linear subspace.

**Prerequisites.** [M09](#m09-quadratic-objectives-and-costs), [M10](#m10-a-derivative-cost-and-terminal-traces).

**Conceptual connection.** This quotient is the spectral model for the free and strictly reset cases. A terminal penalty extends the same geometry to intermediate caps.

**Canonical sources.** [Finite-time frontier](../science/frontier.md) · [Short-time frontier](../science/short-time.md).

### M12 The complete readout cycle

**Central question.** What must be held fixed to make the frontier operational?

**Understanding target.** Specify fixed branches, initial vacuum, one linear port, a shared coherent input, a photon budget, the observation cutoff, the residual cap and the field-distance objective.

**Prerequisites.** [M05](#m05-the-collected-output-field), [M06](#m06-coherent-discrimination), [M07](#m07-reset-at-a-deadline), [M09](#m09-quadratic-objectives-and-costs), [M11](#m11-modes-from-a-rayleigh-quotient).

**Conceptual connection.** Setting all resources together identifies which changes in time, energy, readout strategy, or initial state define a different model.

**Canonical sources.** [Readout model](../science/model.md) · [Scientific account](../science/README.md).

## Research narrative

### M13 A single auxiliary trajectory

**Central question.** How can one state variable encode both cavity responses?

**Understanding target.** Recover each conditional trajectory by applying a different first-order factor to the same auxiliary trajectory, and recover the drive by applying both factors.

**Prerequisites.** [M04](#m04-building-a-causal-response), [M08](#m08-even-and-odd-branch-combinations), [M10](#m10-a-derivative-cost-and-terminal-traces), [M12](#m12-the-complete-readout-cycle).

**Conceptual connection.** Factoring the response gives one variable that controls the entire signal history as well as both endpoints.

**Canonical sources.** [Auxiliary trajectory in the source bridge](BLAIS_BRIDGE.md#from-the-cavity-equations-to-constrained-pulse-design) · [Finite-time frontier](../science/frontier.md).

### M14 The exact signal and endpoint forms

**Central question.** Which parts of the trajectory enter the output, budget, and reset cost?

**Understanding target.** Assign the signal to the squared trajectory norm, the photon budget to the squared differential-operator norm and the reset condition to its value and slope at the cutoff.

**Prerequisites.** [M07](#m07-reset-at-a-deadline), [M09](#m09-quadratic-objectives-and-costs), [M13](#m13-a-single-auxiliary-trajectory).

**Conceptual connection.** These quadratic forms retain all three operational quantities, so the transformed problem compares the same pulses as the cavity model.

**Canonical sources.** [Finite-time frontier](../science/frontier.md).

### M15 Real waveforms attain the optimum

**Central question.** Why can the second drive quadrature be dispensed with in this model?

**Understanding target.** Follow how real and imaginary waveform parts give a positive semidefinite matrix on their real span. Explain how the two trace constraints allow a rank-one optimum of the averaged-cap relaxation.

**Prerequisites.** [M08](#m08-even-and-odd-branch-combinations), [M11](#m11-modes-from-a-rayleigh-quotient), [M14](#m14-the-exact-signal-and-endpoint-forms).

**Conceptual connection.** The rank-one waveform is real and its two occupancies coincide with their average, so it attains the relaxed value under both original caps.

**Canonical sources.** [Finite-time frontier](../science/frontier.md).

### M16 Constructing a finite-time optimizer

**Central question.** How can a given photon budget and terminal cap select an actual pulse?

**Understanding target.** Explain the energy-inner-product eigenproblem with a terminal multiplier, the distinction between an active and an inactive cap, and why exact reset restricts the subspace directly.

**Prerequisites.** [M11](#m11-modes-from-a-rayleigh-quotient), [M14](#m14-the-exact-signal-and-endpoint-forms), [M15](#m15-real-waveforms-attain-the-optimum).

**Conceptual connection.** The spectral solution specifies the constraint-aware trajectory and its corresponding physical drive.

**Canonical sources.** [Finite-time frontier](../science/frontier.md).

### M17 Scaling time to a fixed interval

**Central question.** Where does the fourth power of time come from?

**Understanding target.** Rescale the auxiliary trajectory so its leading curvature cost has unit budget. Recover the fourth power by tracking the trajectory amplitude and the time integral of its square.

**Prerequisites.** [M09](#m09-quadratic-objectives-and-costs), [M13](#m13-a-single-auxiliary-trajectory), [M14](#m14-the-exact-signal-and-endpoint-forms).

**Conceptual connection.** The asymptotic coefficients can be compared on one interval without altering the incident photon budget.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M18 Two terminal photon scales

**Central question.** Why do the common and differential residues allow different relaxations?

**Understanding target.** Track the terminal slope and displacement under the time scaling and identify the two physical photon scales set by them.

**Prerequisites.** [M07](#m07-reset-at-a-deadline), [M08](#m08-even-and-odd-branch-combinations), [M14](#m14-the-exact-signal-and-endpoint-forms), [M17](#m17-scaling-time-to-a-fixed-interval).

**Conceptual connection.** The common contribution survives at a larger photon scale. A much smaller cap can still permit a branch-dependent displacement while suppressing the common term.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M19 When a limiting bound is attainable

**Central question.** How can the limit reproduce a pulse rather than only constrain an optimizer?

**Understanding target.** Understand how uniform curvature control bounds the limiting waveform and its traces. Explain how one can adjust the common terminal combination while preserving the initial traces and terminal position.

**Prerequisites.** [M10](#m10-a-derivative-cost-and-terminal-traces), [M17](#m17-scaling-time-to-a-fixed-interval), [M18](#m18-two-terminal-photon-scales).

**Conceptual connection.** The limiting value needs an upper bound on all pulses and a family satisfying the physical caps at nonzero time.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M20 The exact-reset mode

**Central question.** Why does emptying both branches lead to a clamped endpoint?

**Understanding target.** Translate zero occupancy to zero terminal slope and value, derive the fourth-order mode problem from the curvature quotient and interpret its lowest positive root.

**Prerequisites.** [M11](#m11-modes-from-a-rayleigh-quotient), [M14](#m14-the-exact-signal-and-endpoint-forms), [M17](#m17-scaling-time-to-a-fixed-interval), [M19](#m19-when-a-limiting-bound-is-attainable).

**Conceptual connection.** This mode gives the strict-reset coefficient and supplies a benchmark for explicit feasible depletion pulses.

**Canonical sources.** [Short-time frontier](../science/short-time.md) · [Worked example](BLAIS_BRIDGE.md#worked-example-with-exact-depletion).

### M21 The intermediate mode

**Central question.** What changes when differential residue can remain but the common component must vanish?

**Understanding target.** Explain how fixed terminal slope with free terminal position imposes a natural condition on the third derivative.

**Prerequisites.** [M18](#m18-two-terminal-photon-scales), [M19](#m19-when-a-limiting-bound-is-attainable), [M20](#m20-the-exact-reset-mode).

**Conceptual connection.** The first mode is a half-interval version of the strict-reset mode. Halving its root yields the factor of sixteen in squared output distance.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M22 The unrestricted mode

**Central question.** What sets the best leading coefficient when the terminal cap stops binding?

**Understanding target.** Allow both final value and slope to vary, and relate the resulting two natural boundary conditions to the lowest free-end mode.

**Prerequisites.** [M17](#m17-scaling-time-to-a-fixed-interval), [M19](#m19-when-a-limiting-bound-is-attainable), [M20](#m20-the-exact-reset-mode).

**Conceptual connection.** The unrestricted mode is a reference for the contrast available without an effective depletion requirement.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M23 The differential crossover

**Central question.** What connects strict reset to the intermediate law?

**Understanding target.** Interpret a finite cap at the smaller photon scale as a bound on the normalized final displacement with the final slope forced to zero.

**Prerequisites.** [M18](#m18-two-terminal-photon-scales), [M19](#m19-when-a-limiting-bound-is-attainable), [M20](#m20-the-exact-reset-mode), [M21](#m21-the-intermediate-mode).

**Conceptual connection.** Varying the permitted displacement interpolates between two sharp endpoints in the same curvature problem.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M24 The common crossover

**Central question.** What connects the intermediate law to the unrestricted frontier?

**Understanding target.** Interpret a finite cap at the larger photon scale as a bound on normalized final slope, while final displacement is governed by the variational problem.

**Prerequisites.** [M18](#m18-two-terminal-photon-scales), [M21](#m21-the-intermediate-mode), [M22](#m22-the-unrestricted-mode), [M23](#m23-the-differential-crossover).

**Conceptual connection.** The two separate limiting curves resolve which boundary condition changes first as the cap increases.

**Canonical sources.** [Short-time frontier](../science/short-time.md).

### M25 The upstream command cost

**Central question.** How does the command cost account for a drive that has to rise from rest?

**Understanding target.** Use the one-pole equation to express command energy as the sum of incident energy, a derivative cost and a terminal actuator term.

**Prerequisites.** [M10](#m10-a-derivative-cost-and-terminal-traces), [M14](#m14-the-exact-signal-and-endpoint-forms), [M16](#m16-constructing-a-finite-time-optimizer), [M19](#m19-when-a-limiting-bound-is-attainable).

**Conceptual connection.** The extra costs explain why the same numerical photon budget at the actuator and at the port permits different cavity waveforms.

**Canonical sources.** [Bandwidth](../science/bandwidth.md).

### M26 A finite-bandwidth actuator

**Central question.** How does charging the upstream signal change the fast-time law?

**Understanding target.** Reason from the first-order actuator equation to the extra time integration in the cavity drive and the change from fourth- to sixth-power contrast. Distinguish terminal actuator field from terminal cavity photons.

**Prerequisites.** [M03](#m03-driving-through-one-port), [M17](#m17-scaling-time-to-a-fixed-interval), [M18](#m18-two-terminal-photon-scales), [M25](#m25-the-upstream-command-cost).

**Conceptual connection.** The filter changes signal scaling and endpoint requirements. Its upstream budget defines a different frontier from the bare one-port model.

**Canonical sources.** [Bandwidth](../science/bandwidth.md).

### M27 Residual light from an earlier cycle

**Central question.** What happens if the readout interval starts with a coherent field already in the cavity?

**Understanding target.** Trace the homogeneous conditional responses, then explain how projecting away both decay modes gives an immune receiver and removes the intermediate gain. Distinguish the drive-induced terminal cap from the total photons left in the cavity.

**Prerequisites.** [M04](#m04-building-a-causal-response), [M07](#m07-reset-at-a-deadline), [M12](#m12-the-complete-readout-cycle), [M14](#m14-the-exact-signal-and-endpoint-forms).

**Conceptual connection.** The receiver trades some signal for immunity to both possible coherent offsets. This makes its frontier a different operating point from the vacuum-start task.

**Canonical sources.** [Carryover](../science/carryover.md) · [Readout model](../science/model.md).

### M28 Comparing pulse families at equal resources

**Central question.** How should an analytic optimum be compared with depletion pulse constructions?

**Understanding target.** Match duration, incident photons and achieved residual before comparing contrast, and identify when a hardware pulse optimizes a different quantity such as peak cavity occupancy.

**Prerequisites.** [M09](#m09-quadratic-objectives-and-costs), [M12](#m12-the-complete-readout-cycle), [M16](#m16-constructing-a-finite-time-optimizer), [M26](#m26-a-finite-bandwidth-actuator).

**Conceptual connection.** A fair benchmark distinguishes the effect of allowing more shaping degrees of freedom from the effect of changing the charged resource.

**Canonical sources.** [Matched pulse benchmarks](../science/benchmarks.md) · [Related work](../references/RELATED_WORK.md).

### M29 Checking the waveform and the asymptotics

**Central question.** How can the original cavity equations check a result derived in auxiliary variables?

**Understanding target.** Use independent time-domain convolution or projection to check both incident energy and residual along with output distance, and examine convergence to the root-based constants.

**Prerequisites.** [M04](#m04-building-a-causal-response), [M16](#m16-constructing-a-finite-time-optimizer), [M20](#m20-the-exact-reset-mode), [M21](#m21-the-intermediate-mode), [M22](#m22-the-unrestricted-mode), [M28](#m28-comparing-pulse-families-at-equal-resources).

**Conceptual connection.** The independent computation checks normalization, endpoint constraints and finite-dimensional approximations to the analytical problem.

**Canonical sources.** [Verification](../verification/README.md) · [Short-time frontier](../science/short-time.md) · [Finite-time frontier](../science/frontier.md).

### M30 The frontier as a design rule

**Central question.** What does the experimenter gain by knowing the allowed residual scale?

**Understanding target.** Connect a measured or specified residual cap to the appropriate limiting problem, explain how to recover a pulse and infer ideal discrimination, and identify when bandwidth or carryover calls for a different resource model.

**Prerequisites.** [M12](#m12-the-complete-readout-cycle), [M16](#m16-constructing-a-finite-time-optimizer), [M23](#m23-the-differential-crossover), [M24](#m24-the-common-crossover), [M26](#m26-a-finite-bandwidth-actuator), [M27](#m27-residual-light-from-an-earlier-cycle), [M29](#m29-checking-the-waveform-and-the-asymptotics).

**Conceptual connection.** The full story links cavity physics to a quantified measurement–reset tradeoff and describes which inputs to a pulse-selection decision the theory controls.

**Canonical sources.** [Scientific account](../science/README.md) · [Finite-time frontier](../science/frontier.md) · [Short-time frontier](../science/short-time.md) · [Bandwidth](../science/bandwidth.md) · [Carryover](../science/carryover.md).
