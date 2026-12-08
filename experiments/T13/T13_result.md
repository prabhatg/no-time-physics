# T13 · Equal A phase, A population and detector acceptance still leave B undetermined

Two inequivalent routes gave the same three numerical readings within 5.06×10⁻¹⁵. A’s signed phase was **0.419072**, A’s conditional population was **0.170576**, and the receiver’s detection probability was **0.728295**. At the same receiver gate, the two B readings were **0.251040** and **0.296601**. Their signed difference (R1 minus R2) was −0.045561. Its magnitude exceeds the frozen threshold of 0.020.

| Quantity | R1, AB. / BA. | R2, .AB / B.A |
|---|---:|---:|
| Detection probability m | 0.728295 | 0.728295 |
| Conditional A population | 0.170576 | 0.170576 |
| Signed A phase Q_A | +0.419072 | +0.419072 |
| Rest-calibrated prediction for B | +0.604098 | +0.604098 |
| Signed B phase Q_B | +0.251040 | +0.296601 |
| B minus rest-calibrated prediction | −0.353058 | −0.307497 |
| Zero-outcome probability on the A phase analyzer | 0.285929 | 0.160894 |

Each arm contains one A site, one B site and one empty site. Swapping arms cannot map one route's pair of words to the other. Three positive spatial hopping amplitudes on each graph were adjusted. Both materials kept their exchange strengths. The external gate was 16 ℏ/J and the receiver had 32 sites throughout. [Frozen protocol](T13_protocol.md) · [Route readings](readings.csv) · [Figure](T13.svg)

## What was predicted

The three matched readings include both extra observables that separated T12's routes. Their equality still left different B readings. A distinct quantitative prediction comes from the isolated pulse calibrations. The source-to-A and source-to-B pulse experiments fixed rates of 2/3 and 1 in J/ℏ. Applying the rising A branch to the matched phase gives u=0.324317 ℏ/J and predicts B=0.604098 on each route. That forecast overestimates both gated observations. An arbitrary function of the triple need not use that particular forecast.

The first family pair and the first starting vector satisfied the cuts. The bounded least-squares solve took 74 function evaluations as counted by the optimizer. The full A-only trace contains 582 evaluations, including numerical derivatives and refinement. Only A phase, A population and acceptance were computed on candidate routes. The protocol was frozen in local revision c11a3aeeb985827cd6322002af4c03be6c03cd63 and the inputs and forecasts in local revision 3f2f0ca71f94fde463b7b61d56dfbd0e20417a32 before running the held-out B scorer. [Calibration](calibration.csv) · [A-only trace](selection_A_only.csv) · [Locked routes](locked.csv) · [Primary score](primary.csv)

## Exact equality at nearby settings

An independent rational-arithmetic verifier holds three of the six locked hoppings fixed and permits the remaining three to move by at most 10⁻¹⁴ each. Within that box it proves existence of settings at which **all three matched observables are exactly equal**. At this exact match, B's conditional signed phase separates by at least **0.04556080497856447**. Any single-valued function of the matched triple must miss on at least one route by **0.02278040248928223** or more. Even if the analyzer counts the signed signal per original launch without dividing by detection probability, the certified gap is at least 0.03318172225103071.

The proof bounds the unitary propagation and the derivative of the matching equations, then uses a contracting map on the six-variable system restricted to three free controls. The exact solution is close to the decimal settings in the lock. It need not equal those decimal settings. [Certificate derivation and replay](certificate/README.md) · [Reading bounds](certificate/bounds.csv) · [Contraction bounds](certificate/contraction.csv)

## What A's analyzer still detects

A's phase is the difference between the +1 and −1 outcome probabilities. The two full distributions differ even though their means agree. On R1, A's phase analyzer returned (+1,0,−1) with probabilities (0.566571, 0.285929, 0.147500). On R2 these were (0.629089, 0.160894, 0.210017). The zero outcome is the spectator B population in this three-state model. An observer retaining all outcomes can therefore distinguish the routes. A binary test of A excitation, including a separate outcome for missed launches, does have the same distribution. The orthogonal source–A quadrature X_A is exactly zero on both routes by the bipartite symmetry of the real Hamiltonian. [Symmetry proof](formal/README.md) · [Analyzer distributions](analyzers.csv) · [Complete unnormalized receiver matrices](density.csv)

All ten primary checks and 47 numerical and apparatus controls passed. An independently assembled sparse matrix exponential agreed with dense spectral propagation within 2.06×10⁻¹⁴ for each amplitude and 5.31×10⁻¹⁵ for the raw matrix entries. The blank run detected the carrier on 81.2952% of launches, and detaching the receiver gave zero detection. [Numerical checks](checks.csv) · [Replay](README.md)

The experiment compares ensemble readouts in a model supplied with a graph, a quantum evolution law, strengths and signs of the contacts, ℏ/J, a detector gate time and a pulse-time reference. Its conclusion applies to the three specified measurements on this apparatus. A different instrument may retain route information beyond those measurements.

An independently assembled Chebyshev propagator checked the A-only search records, locked complex matrices and analyzer distributions. All 40 audit checks passed. [Independent checks](audit/audit_checks.csv) · [Per-route analyzer data](audit/analyzer_audit.csv)

## Next comparison

T14 can add the observed zero-outcome probability to the match and continue to withhold the signed B phase until the two routes are locked. With the common acceptance, A excitation, signed phase and vanishing X_A already fixed, that one extra probability fixes the entire position-traced, accepted source–A reduced density matrix in this one-excitation model. A remaining B contrast would then survive every measurement on those two subsystems under the same conditioning. Both experiments would still use an externally timed gate.
