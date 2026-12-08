# T68 · Undoing a clock gate versus recording the return

A second sequence of history sites represents the trip home. At return contacts either apply the inverse phase gate or keep advancing the finite pair’s relative phase. Read the bright port at perfect transfer.

## Preparation, units and supplied structure

A finite open path has a static hopping Hamiltonian in units with ħ=1. A forward hop applies its local clock gate; its reverse applies the adjoint. The walker starts at the head, and a final measurement reads position and the clock. Each site represents a program stage. An outbound stage and an inbound stage can represent the same physical coordinate and still occupy distinct tape sites. Time t, hopping rates, programmed gates, boundaries, preparation and time of inspection are supplied. Endpoint probability is per preparation; conditional probabilities use only endpoint detections. The autonomous part is progress along the tape under a static Hamiltonian.

## Frozen comparison

An inverse sequence erases the relative phase exactly; an advancing sequence yields (1+cos(2Hφ))/2. Both preparations have the same tape length.

A route-length clock advances on every hop regardless of the sign of the physical gate.

The case table in inputs.json is deterministic and includes controls. Score the primary reading in joint bright probability against the forecast in every row with absolute tolerance 2×10⁻¹⁰. Require at least one competing prediction to miss by more than 0.2 in the same units. A missed physical convergence criterion is recorded independently of numerical agreement. Forecasts and instrument use the same stated apparatus and constants; the two evaluation paths are encoded in tape.py.

[Hamiltonian propagation of gate sequences](https://arxiv.org/abs/1906.05233) · [Perfect state transfer](https://arxiv.org/abs/quant-ph/0309131)
