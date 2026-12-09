# T322 · Transfer of the spin calibration to a spin-one clock

The spin-half calibration transferred to the first moments of the linear spin-one clock to 1.1 × 10⁻¹⁴ on held-out guides. An occupied 0.12 rad Jz² term invisible in spin-half calibration moved a spin-one component by up to 0.198417 on those guides.

| Case | Quadratic passes / funded probability | Quadratic passes / issued probability |
|---|---|---|
| 0 | 0.2769667 | 0.238317 |
| 1 | 0.4440972 | 0.3470915 |
| 2 | 0.7665603 | 0.4546642 |

The spin-one phase generator has three levels. For a linear Hamiltonian its first moments obey the same rotation law by the angular-momentum commutators. In a spin-half reference Jz² is proportional to the identity, whereas it is not for spin one. The failure identifies the assumption of a purely linear generator across materials.

## Issued and conditional readings

The mean and signal columns refer to spin-one x (joint guarantee includes all three linear-generator moments). A blank outcome in paths.csv.gz indicates a miss or an unfunded read. Coverage in the last two probability columns requires a paid count whose whole compatible interval meets the 0.01 individual target on the endpoint described in the protocol.

| Case | Motion miss | Exhausted at return | Funded | Detector losses / issued | 0.01 coverage / funded | Delivered guarantee / issued | Mean / funded | Signal / issued |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.1395463 | 0.0000000 | 0.8604537 | 0.0000000 | 0.8615381 | 0.7413137 | 0.3295068 | 0.2835253 |
| 1 | 0.2184334 | 0.0000000 | 0.7815666 | 0.0000000 | 0.8815597 | 0.6889977 | 0.1611536 | 0.1259523 |
| 2 | 0.3375265 | 0.0693510 | 0.5931226 | 0.0000000 | 1.0000000 | 0.5931226 | 0.1018413 | 0.0604044 |

## Scope

material/representation transfer of the same pulse calibration in a specified generator class. This comparison used synthetic material and analyzer dynamics. The simulator supplied event order, finite guide adjacency, marker scale, update angles, quantum readout law, classical constitutive coefficients for the spatial probes and the separate energy-token budgets. It did not infer a universal proper time or an absolute distance scale.
