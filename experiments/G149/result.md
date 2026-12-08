# G149 · Magnetic fluctuations split equal-hop string energies

Two static charge pairs with the same graph separation of two edges gave different ground-state energy costs. At K = 0.8 the vacuum-subtracted costs were **0.907125** for 0→2 along the lower edge and **0.698664** for 0→4 across one square. The signed diagonal-minus-straight difference was −0.208461. At K = 0 both energies equaled 1.

## What a static energy reading identifies

The electric field attaches a string to the pinned source pair. Two shortest routes join the diagonal pair. A magnetic plaquette move interchanges the corresponding strings directly. The straight pair has one shortest route; a plaquette move must also visit longer electric strings. This explains the sign of the small-K splitting. A single-link tension calibrated at K = 0.8 predicted 0.921178 for both two-edge configurations and missed the diagonal cost by 0.222514. The result depends on this small open-boundary ladder and the prescribed magnetic coupling.

The first sparse eigenvalue check returned 2 for the K = 0 vacuum. The exact diagonal minimum and dense solver give 0. This failed the preregistered solver-agreement check. The preserved first run records that failure. In the corrected cross-check, shift-invert Lanczos uses a shift below the lower bound −2K on the spectrum. Its largest absolute energy difference from the dense solver was 7.39×10⁻¹⁵. Raising the electric circulation cutoff changed a potential by at most 2.65×10⁻⁸. The signed splitting, dense predictions, study parameters and criterion are the original ones.

[Original solver results](first_run/README.md)

[Registered protocol](protocol.md) · [Simulated observations](observations.csv) · [Checks](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
