# Dispersive Readout Reset Frontier

**How much readout signal can a coherent pulse extract while leaving a dispersive resonator nearly empty?** At fixed cycle duration and incident photon budget, the optimal pulse balances two terminal field components. They produce separate residual-photon scales and a sharp intermediate regime.

For a vacuum-start linear resonator measured over the full drive window, the short-time contrast is proportional to $`T^4`$. At the same duration and incident budget, the leading contrast with an intermediate residual cap is **16 times** the exact-reset contrast. With a loose cap it is **40.49 times** as large.

| Question | Result | Account |
| --- | --- | --- |
| What is the best coherent pulse at finite time? | A real envelope attains the global optimum. One spectral calculation and a scalar multiplier give the tradeoff. | [Finite-time frontier](science/frontier.md) |
| When does relaxing reset help? | The residual crossovers are $`\kappa\chi^2NT^3`$ and $`\kappa NT`$. | [Short-time limits](science/short-time.md) |
| What if the command passes through a finite-response drive line? | A one-pole actuator changes the law to $`T^6`$ under an upstream photon budget. | [Finite bandwidth](science/bandwidth.md) |
| What if earlier rounds leave an unknown coherent field? | A receiver discarding both ringdown modes has the same leading contrast for strict and intermediate caps on the drive-induced residual. | [Coherent carryover](science/carryover.md) |

Here $`\kappa`$ is the energy decay rate, $`\pm\chi`$ are the two frequency shifts, and $`N`$ is the incident photon budget. Contrast is the squared separation of the conditional output amplitudes on $`[0,T]`$. All shaping, including depletion, is charged to that interval. See the [model](science/model.md) for the binary error formula and scope.

## Design a pulse

1. Supply the measured resonator parameters, the duration, the incident photon budget, and the maximum residual occupation for either qubit state.
2. Solve the [real spectral problem](science/frontier.md#the-scalar-spectral-problem). Apply the transfer inverse to the selected mode to obtain the incident envelope.
3. Send the same envelope under either hypothesis. Retain the matched temporal mode of the outgoing field and use its state-dependent separation for detection.

The [finite-time benchmarks](science/benchmarks.md) compare pulse families at matched incident photons and terminal caps. The [related-work guide](references/RELATED_WORK.md) credits derivative shaping and describes how this objective differs from intracavity photon budgets and separately optimized depletion.

## Read or reproduce

- Follow the [science map](science/README.md) from the measured field to the optimal pulse and the short-time constants.
- Use the [Blais review bridge](learning/BLAIS_BRIDGE.md) to connect circuit QED to the model and work through an exactly resetting pulse. The [30 milestones](learning/MILESTONES.md) chart the full argument.
- Run the [verification commands](verification/README.md) to reproduce the numerical checks. The [reading guide](llms.txt) maps specific questions to the relevant proof.

The theory assumes coherent probes, a linear dispersive response and a fixed qubit state during each pulse. The contrast ratios are same-budget, same-duration results. A repeated device cycle also depends on its initial field, drive transfer function, and the validity of the low-occupation approximation.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
