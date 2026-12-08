# T67 · A static tape transports the two-clock turnaround

Can a finite clock pair produce the turnaround reading when a static Hamiltonian advances the program? Use five outward and five inward local gates, a sudden turn and both spin bands. Read joint counts per launch as well as the conditional clock.

## Preparation, units and supplied structure

A finite open path has a static hopping Hamiltonian in units with ħ=1. A forward hop applies its local clock gate; its reverse applies the adjoint. The walker starts at the head, and a final measurement reads position and the clock. Each site represents a program stage. An outbound stage and an inbound stage can represent the same physical coordinate and still occupy distinct tape sites. Time t, hopping rates, programmed gates, boundaries, preparation and time of inspection are supplied. Endpoint probability is per preparation; conditional probabilities use only endpoint detections. The autonomous part is progress along the tape under a static Hamiltonian.

## Frozen comparison

On an open tape, a unitary change of basis factors the scalar endpoint amplitude from the ordered gate product. Compare that prediction with full position × clock diagonalization.

Counting a correct conditional clock reading as a success on every launch ignores finite arrival probability.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in joint endpoint and bright probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.1 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in tape.py.

[Hamiltonian propagation of gate sequences](https://arxiv.org/abs/1906.05233) · [Perfect state transfer](https://arxiv.org/abs/quant-ph/0309131)
