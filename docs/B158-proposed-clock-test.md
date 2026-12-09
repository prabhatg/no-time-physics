# Proposed next clock test: two rest calibrations through a finite turnaround

T379 found a normalized reunion-rate split of −0.0666146624 between two simulated matter clocks at speed 0.6. Each clock had an independent rest calibration. Its turnaround, coherent reference and synchronous walk steps were supplied. The new comparison asks how much of the split survives when the site and update spacing are reduced together and a finite local actuator reverses the clocks.

### Prediction from the surviving dispersion law

Let a label refinement relative to the T379 simulation. At fixed physical rest rates the two coin angles are θA = 0.25a and θB = 0.8a. Keep physical leg duration, peak speed and the light-propagation scale fixed with 40/a updates per ideal leg. The imposed limiting signal speed is one cell per update. At v=0.6, the positive-band dispersion cos ω = cos θ cos k gives sin k = γv tan θ and sin ω = γ sin θ, with γ = 1/√(1−v²). The rest-normalized phase along a ballistic leg is R = (ω−vk)/θ. On this branch R = 1/γ − γv²θ²/6 + O(θ⁴). Thus finite-resolution species errors can approach a common value even though a single scalar already fails on the original grid.

| Site and step scale a | Rate A | Rate B | Signed gap B−A |
|---:|---:|---:|---:|
| 1 (T379 control) | 0.795165665 | 0.728551002 | −0.066614662 |
| 1/2 | 0.798819181 | 0.786981975 | −0.011837206 |
| 1/4 | 0.799706476 | 0.796940601 | −0.002765875 |
| 1/8 | 0.799926723 | 0.799246348 | −0.000680376 |

The last three rows are prospective analytical forecasts for ideal reversal. They have no new detector outcomes. The ideal optical benchmark remains 0.8 on the steady legs. Its comparison assumes the prescribed propagation and motion of its mirrors. [Numerical forecasts](../supplements/B158-clock-forecasts/predictions.csv) · [Calculation](../supplements/B158-clock-forecasts/forecast.py) · [T379 evidence](B141.md)

### Comparison that would separate the explanations

First implement the coasting refinement control with relaunched finite packets of two widths to bound bandwidth effects. Then replace the ideal reversal with a finite recoiling trap. At each resolution freeze both rest frequencies, the mechanical force calibration, readout phase branches, trap compliance, and the independently marked ruler before scoring. Register numerical forecasts for the actual finite path from the paid impulse record, a rival that uses the two asymptotic leg speeds alone, and an actuator that returns the same impulse in the opposite contact order. Compare the two matter phases and an optical return at the same local rendezvous. Count every launch and lost or exhausted record. Read the ruler using endpoint marks under a known load independently of all three clock counts.

Resolve rate differences of 0.0002 or less to distinguish the finest-grid prediction from exact equality. A coasting gap inconsistent with the frozen table after accounting for packet width and numerical convergence would defeat this dispersion explanation at that resolution. If coasting follows the table but an extra gap survives the finite turnaround and reverses with contact order, the actuator carries clock information omitted by ballistic transport. Independently running the clocks on a local exchange scheduler would then test how much of their recovered agreement relies on the common lattice tick. This is a design for the next batch.
