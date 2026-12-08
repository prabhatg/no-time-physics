# T104 · Clock selection and bin-resolved phase in the autonomous detector

Giving the predictor a dark calibration on the actual 18-site route distinguished geometry-transfer failure from finite clock disturbance. The held pooled full-flight errors were 0.016109, 0.025907 and 0.026895 for A, B and their exchange. The largest eligible half-unit bin errors were 0.006225, 0.040073 and 0.019624. The joint 0.01 criterion failed. Even when a conditional phase fits within each bin, assigning the wrong relative probability to bins can spoil its pooled reading.

| Local contrast η | Pooled errors A / B / exchange | Largest bin errors A / B / exchange |
|---:|---|---|
| 0.03 | 0.001138 / 0.002839 / 0.002286 | 0.000039 / 0.000276 / 0.000133 |
| 0.40 | 0.016109 / 0.025907 / 0.026895 | 0.006225 / 0.040073 / 0.019624 |
| 0.90 | 0.040917 / 0.083677 / 0.071249 | 0.029733 / 0.150662 / 0.086342 |

At held, removing the known free-flight phase gave contact-only pooled errors 0.003031, 0.027644 and 0.013456. The held home-yield span was 0.000714 across the four energy preparations, below its registered 0.001 detection threshold. The returned B-excited population nevertheless shifted from 0.5 to 0.546728. The larger shift in this conditional fraction and the small absolute yield span have different denominators. At strong contrast the span reached 0.001923; at zero contrast it vanished. Counting all outcomes preserves the initial energy-diagonal population.

The conditional trigger record is a physical coincidence between a finite independent stopping counter and the carrier state. The counter finishes on the same marginal time law for every input preparation. Separate models allowing energy-dependent counter rates change that assumption. The [trigger-record supplement](trigger-record/) tests a variant in which the clock energy changes the final counter transition.

## Scope

A single terminal reaction of a 16-cell counter samples two orthogonal return modes at a common folded home station. The registered tick bins describe when the reaction occurred; they do not schedule it. Before the reaction, the two-particle Hamiltonian evolves on a supplied lattice and the counter uses a continuous-time kinetic law. The nominal baseline, band and clock gap scales, moving/home frequency ratio of 0.8, rate-one attempts and finite observation window are inputs. Traveling and stationary qubits initially share one excitation per material. All results are simulations.

[Pre-scoring protocol](protocol.md) · [Readings](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
