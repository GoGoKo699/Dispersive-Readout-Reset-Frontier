# Science guide

Fast repeated readout needs both field separation during the cycle and a small terminal cavity field. The terminal requirement constrains two different components of the same pulse response. The analysis starts with the ideal coherent readout problem, then changes the drive and receiver separately.

| Question | Route |
| --- | --- |
| What resources and measurements define contrast? | [Model and receiver](model.md) |
| Why does a real pulse suffice when complex drives are allowed? | [Quadratic reduction and converse](frontier.md#a-single-quadrature-attains-the-optimum) |
| Which pulse achieves the finite-time optimum? | [Spectral optimization](frontier.md#the-scalar-spectral-problem) |
| Where do the factors 16 and 40.49 come from? | [Residual scales and beam eigenmodes](short-time.md) |
| How does a finite rise time affect the limit? | [Upstream budget and actuator termination](bandwidth.md) |
| How can a receiver reject coherent history? | [Projection and the modified frontier](carryover.md) |
| How do common pulse families compare inside the model? | [Numerical checks and finite-time comparisons](benchmarks.md) |

The [related work](../references/RELATED_WORK.md) describes the inherited transfer construction and earlier resource choices. For a first derivation from the cavity equations, see the [educational bridge](../learning/BLAIS_BRIDGE.md).
