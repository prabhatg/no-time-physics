# G108 · An isolated contact predicts the size and energy of a mobile bound pair

On the 32-site ring, material B had a **75.8935% probability of coincident constituents** and a **mean separation of 0.279351 graph hop**. Without attraction those readings were 3.125% and 8 hops. Both pairs contained exactly two distinguishable excitations. An additive constant could have fitted the observed ground energy of a free pair, but would have missed the interacting contact probability by 0.727685.

| Isolated attraction U/E₀ | Ground energy / E₀ | Mean separation (hops) | Coincident fraction |
|---:|---:|---:|---:|
| 0 | −2.574004 | 8.000000 | 0.031250 |
| 2 | −3.259678 | 0.508141 | 0.613558 |
| 3 | −3.952910 | 0.279351 | 0.758935 |
| 4 | −4.756627 | 0.174112 | 0.840932 |

The input was G101's one-contact amplitude and an independent Ramsey measurement of the attractive energy when both particles occupy the same site. Uniform translation allows an exact reduction to the relative separation. The forecast located the unique energy below the free spectrum from 1 = (U/L) Σq[ε(q)−E]⁻¹, where ε(q)=−4J cos q. The coordinate evaluator assembled the separate local hops of each particle, diagonalized the translation sector and binned position probabilities by shortest ring distance. The frozen comparison included three ring sizes; the full L=32 interacting energies approached the infinite-chain limit −√(U²+16J²) to better than 10⁻⁶ E₀. Formal checks cover a free-distance count and a bound-energy inequality conditional on that infinite-volume formula.

The quantum Hamiltonian, graph adjacency, overlap interaction, initial ground-state preparation and phase unit ħ=E₀T₀ were given. The distance is an inferred distribution on that graph. This is a two-particle Hubbard analogue of binding. [Calibrated responses](bound_calibration.csv) · [Separation bins](separations.csv) · [Protocol](protocol.md) · [Checks](checks.csv) · [Figure](figure.svg) · [Analytic Hubbard benchmark](https://doi.org/10.1088/0953-4075/41/16/161002)
