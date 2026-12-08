# G132 · A weak local bond reduces successful clock delivery

Weaken or cut one central hopping on a shaped open tape. Apply the same compact rotation on each successful forward hop. Score the per-launch probability of delivery and separately record the conditional register fidelity.

## Preparation, units and supplied structure

A finite open path has a static hopping Hamiltonian in units with ħ=1. A forward hop applies its local clock gate; its reverse applies the adjoint. The walker starts at the head, and a final measurement reads position and the clock. Each site represents a program stage. An outbound stage and an inbound stage can represent the same physical coordinate and still occupy distinct tape sites. Time t, hopping rates, programmed gates, boundaries, preparation and time of inspection are supplied. Endpoint probability is per preparation; conditional probabilities use only endpoint detections. The autonomous part is progress along the tape under a static Hamiltonian.

## Frozen comparison

Exponentiate the scalar tridiagonal path with the changed bond. Compare against joint position and two-state register evolution. A negative fidelity sentinel denotes zero yield.

An unchanged ideal transfer profile depends only on tape length and interrogation duration.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in endpoint probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.2 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in tape.py.

[Hamiltonian propagation of gate sequences](https://arxiv.org/abs/1906.05233) · [Perfect state transfer](https://arxiv.org/abs/quant-ph/0309131)
