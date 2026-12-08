# G131 · Can a programmed clock arrive with unit probability?

At t=π a ten-edge shaped tape delivered with unit probability, while uniform unit hoppings delivered with probability 0.000143008. The shaped tape used larger central couplings. This is a fixed-time comparison under different coupling budgets.

## Comparison

Compare the same finite tape with uniform hopping and with couplings sqrt(j(N+1−j))/2 for edges j=1..N. The shaped tape transfers with sin(t/2)^(2N). A uniform open chain has a sine-mode spectral sum. Simulate each with local symmetric hopping.

Assigning the shaped-chain law to both predicts a perfect arrival at π regardless of the actual couplings. The maximum absolute forecast error across 18 registered cases was 6.66e-16 endpoint probability. The largest rival error was 0.999857 in case 17, with observed 0.000143008 and rival 1.

## Interpretation

A finite open path has a static hopping Hamiltonian in units with ħ=1. A forward hop applies its local clock gate; its reverse applies the adjoint. The walker starts at the head, and a final measurement reads position and the clock. Each site represents a program stage. An outbound stage and an inbound stage can represent the same physical coordinate and still occupy distinct tape sites. Time t, hopping rates, programmed gates, boundaries, preparation and time of inspection are supplied. Endpoint probability is per preparation; conditional probabilities use only endpoint detections. The autonomous part is progress along the tape under a static Hamiltonian.

[Pre-scoring protocol](protocol.md) · [Forecast](forecast.csv) · [Raw readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
