# G132 · A weak local bond reduces successful clock delivery

Cutting the center bond removed all endpoint clicks, including at the ideal transfer time. With a nonzero weak bond, the conditional register fidelity stayed at one to numerical precision even as successful deliveries fell. Conditional fidelity has no value at zero yield.

## Comparison

Weaken or cut one central hopping on a shaped open tape. Apply the same compact rotation on each successful forward hop. Score the per-launch probability of delivery and separately record the conditional register fidelity. Exponentiate the scalar tridiagonal path with the changed bond. Compare against joint position and two-state register evolution. A negative fidelity sentinel denotes zero yield.

An unchanged ideal transfer profile depends only on tape length and interrogation duration. The maximum absolute forecast error across 12 registered cases was 4.44e-16 endpoint probability. The largest rival error was 1 in case 2, with observed 0 and rival 1.

## Interpretation

A finite open path has a static hopping Hamiltonian in units with ħ=1. A forward hop applies its local clock gate; its reverse applies the adjoint. The walker starts at the head, and a final measurement reads position and the clock. Each site represents a program stage. An outbound stage and an inbound stage can represent the same physical coordinate and still occupy distinct tape sites. Time t, hopping rates, programmed gates, boundaries, preparation and time of inspection are supplied. Endpoint probability is per preparation; conditional probabilities use only endpoint detections. The autonomous part is progress along the tape under a static Hamiltonian.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
