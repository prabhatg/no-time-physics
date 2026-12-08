# T14 · The complete local A record leaves a smaller B ambiguity

**The primary prediction missed.** Two routes matched detector acceptance and the complete conditional state available to the source and probe A. The observed difference in B's signed phase was **+0.018070** (R1 minus R2), short of the frozen discrimination threshold of **0.020**. All eleven other primary checks passed, including the four-coordinate match. The routes were retained as selected.

**A separate exact result establishes a nonzero ambiguity.** At nearby settings where the local states and acceptances coincide exactly, the conditional B gap is at least 0.0180699011317687 and remains below 0.020. Every prediction based only on that local state and acceptance must therefore err by at least 0.00903495056588435 on one of the routes. The signed B signal per original launch, before conditioning on detection, differs by at least 0.0134870003347591. These are consequences of the specified Hamiltonian and gate. [Frozen scores](primary.csv) · [Certificate and proof](certificate/README.md) · [Observable bounds](certificate/bounds.csv)

| Quantity | R1, B.A / AB. | R2, .BA / A.B |
|---|---:|---:|
| Chain detection probability per launch | 0.746379 | 0.746379 |
| A phase Q_A | +0.076567 | +0.076567 |
| Conditional A population | 0.158255 | 0.158255 |
| A analyzer zero probability | 0.240939 | 0.240939 |
| B predicted from the separate rest calibrations | +0.114710 | +0.114710 |
| Observed B phase Q_B | +0.399248 | +0.381178 |
| B minus rest-calibrated prediction | +0.284537 | +0.266467 |
| B signed signal per launch | +0.297990 | +0.284503 |
| A–B coherence, 2 Re rho[B,A] | +0.096591 | +0.060429 |

The unit for each signed quadrature is dimensionless. The probabilities and phases in the table are conditional on chain occupancy except where marked per launch. The real second quadratures of A and B vanish by symmetry. [Per-route readings](readings.csv) · [Full matrices](density.csv) · [Figure](T14.svg)

## Why the full A state matches

T13's routes could be distinguished by the zero outcome of A's phase analyzer. T14 included that probability in the selection. Once the chain location is discarded and the unobserved B mode traced out, the source–A state has three possible occupations: neither is excited (vac), only S is excited, or only A is excited. In the one-excitation model the only local coherence is between S and A. The vacuum weight equals p0, the A weight equals p_A and the source weight follows from normalization. The signed A phase fixes the imaginary part of the S–A coherence. A real bipartite Hamiltonian on this graph forces the real part to vanish at every site and gate. These facts determine the entire reduced density matrix, including all conditional measurement probabilities on these two internal modes. Matching m also fixes the unnormalized matrix per launch.

On the decimal locks, the largest mismatch in (Q_A,p_A,m,p0) was 3.31×10⁻¹⁵ and dense propagation estimated the conditional local trace distance as 5.19×10⁻¹⁵. Certified propagation at those same decimal controls encloses it around 2.32×10⁻¹⁵, below the numerical solver discrepancy. The A phase analyzer gave (+1,0,−1) probabilities (0.417814, 0.240939, 0.341247) on both routes. B's corresponding +1 probabilities were 0.620496 and 0.611461. At the exactly matched settings guaranteed by the certificate, every source–A measurement on this position-traced local state has the same outcome probabilities. The B phase analyzer has a total-variation distance equal to half the signed B gap because its zero probability p_A is then common. This scope permits access to the two internal modes and the detection flag at one gate. Resolving chain site, monitoring the full earlier history or measuring the B mode can provide additional information. [Local state lock](marginal_lock.csv) · [Pair differences](pair.csv) · [Analyzer distributions](analyzers.csv) · [Certified local matrices](certificate/marginal.csv) · [Distance bounds](certificate/distance.csv)

## Selection and numerical verification

The independent rest fits gave exchange rates 2/3 and 1 in J/ℏ. Applying the rising A calibration branch to the selected phase gives u=0.057482 ℏ/J and the common scalar prediction +0.114710. This tests one transfer law; the exact ambiguity additionally covers all single-valued functions of the complete local state and m. Neither inferred u nor this calibration determines the external gate t=16 ℏ/J.

Both routes used two length-three arms with distinct contact words, positive real spatial hoppings and the same 32-site receiver. The first start on the first pair reached a small residual but failed a guard on the hopping range. The next predetermined start on that pair passed. The A-side search, marginal and forecasts were frozen before opening either B-phase result in the score command. The protocol and lock were recorded in local revisions d9e0e72 and 072eba2, respectively. The search retained 1,353 A-side residual evaluations. [Selection trace](selection_A_only.csv) · [Attempts](attempts.csv) · [Fixed routes](locked.csv) · [Calibration](calibration.csv)

All 53 numerical and apparatus controls passed. An independently assembled sparse exponential agreed with dense spectral evolution to 1.26×10⁻¹⁴ in each full-state amplitude and 4.36×10⁻¹⁵ in each unnormalized receiver-matrix entry. Blank arms delivered 77.6237% occupancy and detaching the receiver produced zero. A clean rerun reproduced all 15 selection and scoring files byte for byte, including the failed primary threshold. The graph, forward quantum law, launch state, phase conventions, ℏ/J, gate and rest-pulse durations remain supplied. [Control table](checks.csv) · [Reproduction instructions](README.md)
