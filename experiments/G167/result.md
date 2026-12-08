# G167 · Does the completion clock identify the range of the scattering contact?

The six-site increase in the contact baseline produced a 6.59419-site estimate from conversion-confirmed home coincidences. Its +0.59419 error exceeded the registered 0.5-site bound. Removing the known stopping-time density from the sampling weights gave 6.91378 sites over the same finite observation window. Sampling preference alone does not explain the remaining discrepancy.

| Baseline in sites | Tagged home events per launch | Mean tagged trigger time | Mean after inverse weighting |
|---:|---:|---:|---:|
| 12 | 0.0035083 | 13.33901 | 14.54229 |
| 18 | 0.0013571 | 19.93320 | 21.45607 |

The reference velocity was fixed at two sites per time unit and the two-way factor was two. The stopping counter by itself had the same mean completion time for both configurations and inferred zero extra sites. Supplying a shared three-unit electronics latency canceled in the difference; a two-unit excess latency at the longer baseline shifted both estimates by two sites. Knowing the reaction-time law helps separate gate selection from motion but leaves finite bandwidth, inelastic propagation, mode-selective readout and censoring. These probes were evaluated on a supplied metric lattice.

## Scope

A single terminal reaction of a 16-cell counter samples two orthogonal return modes at a common folded home station. The registered tick bins describe when the reaction occurred; they do not schedule it. Before the reaction, the two-particle Hamiltonian evolves on a supplied lattice and the counter uses a continuous-time kinetic law. The nominal baseline, band and clock gap scales, moving/home frequency ratio of 0.8, rate-one attempts and finite observation window are inputs. Traveling and stationary qubits initially share one excitation per material. All results are simulations.

[Pre-scoring protocol](protocol.md) · [Readings](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
