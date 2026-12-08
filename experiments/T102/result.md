# T102 · A battery-driven stopping counter interrogates two return ports

The finite stopping counter completed its fourth upward net step by the observation deadline on 99.4068% of held launches. When that transition physically interrogated the two incoming modes, 0.29211% of launches registered at home and 1.56469% at bypass. A triggered blank accounted for 97.55002%; another 0.59318% had no counter trigger by the deadline. A blank ended that launch's readout permanently.

| Held terminal record | Per 100 launches | Mean trigger time among records |
|---|---:|---:|
| Home | 0.29211 | 16.88384 |
| Bypass | 1.56469 | 19.02528 |
| Triggered blank | 97.55002 | 9.82830 |
| No trigger by 40 | 0.59318 | — |

The unconditional mean trigger time among completed counters was 9.99380. Using a uniform interrogation time over the same window, reweighted only by overall completion, predicted 0.50892 home captures per 100 starts. The −0.002168 difference in launch probability crossed the registered 0.001 threshold. A transparent contact still produced 0.05139 home records per 100 launches, with zero converted returns. At held, 0.13571 per 100 launches both registered home and had a converted internal store.

The generator replaces B27's repeated observer-timed tests with a one-shot transition. Until it fires, the counter has no backreaction on the carrier. A pre-sampled time drawn from the same stopping distribution therefore yields identical primary records. Postselection correlates the trigger time with the accepted port. These records establish occupation of a mode when the physical counter fired; they give no first crossing time of the carrier. A separate small-specimen calculation integrated all transient and absorbed **density matrices** under a single joint generator. The largest difference from the factorized reaction flux was 1.01×10⁻¹⁵. [Joint-generator implementation check](generator-check/README.md) · [Numerical results](generator-check/results.csv)

## Scope

A single terminal reaction of a 16-cell counter samples two orthogonal return modes at a common folded home station. The registered tick bins describe when the reaction occurred; they do not schedule it. Before the reaction, the two-particle Hamiltonian evolves on a supplied lattice and the counter uses a continuous-time kinetic law. The nominal baseline, band and clock gap scales, moving/home frequency ratio of 0.8, rate-one attempts and finite observation window are inputs. Traveling and stationary qubits initially share one excitation per material. All results are simulations.

[Pre-scoring protocol](protocol.md) · [Readings](observations.csv) · [Time bins](arrival_bins.csv) · [Figure](figure.svg) · [Replay](README.md)
