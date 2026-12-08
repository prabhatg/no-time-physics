# T103 · Can a dark calibration transfer across a longer flight?

The short-route dark calibration failed to predict the clock phases on the longer flight. Translating its two capture envelopes by the nominal six-unit flight delay predicted a home yield of 0.0031821 and a bypass yield of 0.0170035 per launch; observations were 0.0029211 and 0.0156469. Both absolute yield errors passed 0.01, although each relative error was approximately 9%.

| Held clock | Pooled full-flight error | Weighted bin error | Largest eligible bin error |
|---|---:|---:|---:|
| A | 0.031095 | 0.343862 | 2 |
| B | 0.190590 | 0.369164 | 2 |
| Exchange | 0.108083 | 0.355957 | 2 |

Of 58 eligible half-unit bins, 11 contained measured home captures where the shifted calibration predicted exactly zero. Their registered error penalty was 2. They include early launch/reader overlap: the transparent contact can register a home observation long before a nominal out-and-back flight. Later finite wave packets also spread and scatter. The measured pooled fringes themselves exceeded 0.01 for all three clocks, so the held conclusion does not depend on the absent-bin penalty.

The prospective rule used only the 12-site dark response and the specified free speed when forecasting the 18-site case. It made no new fit to material A, material B or the exchange at the longer distance. Reducing the clock contrast did not repair geometry transfer: the weak case still had pooled errors 0.022433, 0.179954 and 0.097309. At the strong contrast B's pooled error reached 0.244525. Predicting an absolute yield with a tolerance larger than several of the observed yields is a weak test on its own.

## Scope

A single terminal reaction of a 16-cell counter samples two orthogonal return modes at a common folded home station. The registered tick bins describe when the reaction occurred; they do not schedule it. Before the reaction, the two-particle Hamiltonian evolves on a supplied lattice and the counter uses a continuous-time kinetic law. The nominal baseline, band and clock gap scales, moving/home frequency ratio of 0.8, rate-one attempts and finite observation window are inputs. Traveling and stationary qubits initially share one excitation per material. All results are simulations.

[Pre-scoring protocol](protocol.md) · [Readings](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
