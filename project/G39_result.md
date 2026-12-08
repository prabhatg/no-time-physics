# G39 · Can participating emitters and receivers carry a distance-dependent signal?

**Private research checkpoint, 7 December 2026**

A source and receiver built from events in one causal order reproduced the ensemble inverse-distance law in a particular preparation. At three times the calibration distance, the mean static receiver reading was **0.32185 ± 0.01036** of the near reading. The independent finite-aperture continuum prediction was **0.33338**. The uncertainty is one Monte Carlo standard error, including uncertainty in the near calibration. A single small receiver gate at that distance recorded zero on **58.24%** of trials. Both results describe the same simulated instrument.

## Which physical events took part?

The primary experiment selected an emitting region and a receiving region from one Poisson distribution of events in prescribed flat 3+1 spacetime. An emission reached a receiver when the emitter preceded it and no event lay causally between them. Every event could block a signal, including other events of both instruments. For a steady source the receiver counted these links with a fixed normalization. For a harmonic source each link also carried the signed source phase relative to the receiving clock.

The experiment used one real gain from the static near receiver. Held-out comparisons changed distance, source activation, aperture, event density and frequency as specified in the protocol. The continuum benchmark averaged the retarded massless scalar response over the same two apertures. The distributed source and receiver therefore made a different physical prediction from the regular timelike marks in G38. Both comparisons retain every intervening material event.

| Near-to-far comparison | Simulated reading | Independent reference or control |
|---|---:|---:|
| Static mean at 1.8 times the near distance | 0.04363 ± 0.00122 | 0.04421 |
| Static mean at 3 times the near distance | 0.02561 ± 0.00082 | 0.02653 |
| Harmonic mean at triple distance, angular frequency 4 | 4.69% relative complex error | Finite-aperture phase and amplitude |
| Gates with zero links at triple distance, receiver cube side 0.26 | 58.24% | 56.33% among gates containing at least one receiver event |
| Gates with zero links at triple distance, cube side 0.38 | 19.92% | Same source and near gain |

The absolute static readings are in the calibrated model units. The two aperture selections on each world share the same events. The four independent ensembles contained 11,264 worlds and 98,030,684 events. All full-drive comparisons fell within the frozen 22% complex-error threshold. The largest discrepancy was 11.09%. Holding the expected drive fixed as the active fraction fell from one to one half required doubling each active event's amplitude. At the far receiver the compensated and uncompensated static readings were 0.02508 and 0.01254 respectively. Density-independent microscopic source strength remains an open physical requirement.

## What follows analytically?

For two marked endpoints at spatial separation \(r\) and positive time separation \(u\geq r\), the empty-interval probability is
\[
P(\text{cover}\mid u,r)=\exp[-\rho\pi(u^2-r^2)^2/24].
\]
Here \(c=1\), the Poisson density is \(\rho\), and the exponent is the expected number of other events inside the causal interval. The multivariate Mecke identity turns the sum over actual pairs in disjoint Poisson regions into a two-endpoint integral against the remaining process. In the high-density limit the normalized temporal kernel becomes the retarded light-front distribution. The resulting Fourier response approaches the aperture average of \(e^{-i\omega r}/(4\pi r)\). At the tested finite densities the direct simulation agreed with the independently integrated expectation within 1.96 whole-world standard errors. This proposition depends on the supplied event distribution, volume measure and normalization. Earlier scalar causal-set propagator and transmission results supply the comparison. [Last and Penrose, theorem 4.4](https://stoch.math.kit.edu/img/Last/lastpenrose2017.pdf) · [Johnston](https://arxiv.org/abs/0806.3083) · [Dowker, Henson and Sorkin](https://doi.org/10.1103/PhysRevD.82.104048)

## What broke when the instruments changed?

| Intervention | Result | Physical implication |
|---|---|---|
| Replace distributed marks with regularly spaced timelike clocks | At triple distance the coarse clocks gave 0.33423. Refining either clock from 1/16 to 1/2048 gave 0.09991 with the same gain. | The latest eligible emission obstructs earlier ones. The admissible time behind the light front is bounded by the shorter of the two tick spacings. Clock refinement and increasing bulk density give different limiting answers depending on their order. |
| Let a finite reservoir release its accumulated pump tokens at each tick | Integer source ledgers closed in all 96 histories. Worst held-out static transfer errors for two receiver exposure rules were 47.4% and 58.6%. | Conserving tokens at release permits an incorrect propagated amplitude. Weights based on the preceding receiver gap preferentially select longer gaps. The next-gap readout becomes available at the following tick. |
| Include the pump deposits themselves as causal blockers | In the post-score audit, a deposit could block only during the source-side delay \(A\) between the release and light front. The extra survival factor was \(e^{-\nu A}\). At doubled distance with both tick rates 8, the next-gap static mean fell to 0.7180 of the internal-deposit prediction. | Exact ledger closure leaves open which internal events participate in transport. Independent quadratures agreed to 1.2 × 10⁻¹² or better on the audit's stated error measures. |
| Change the physical clock or receiver cadence | On an imposed noiseless transfer law, independent one-stage clocks with the same mean frequency retained 0.0109 coherent amplitude after four cycles at unit distance. Sixteen-stage clocks retained 0.7637. In another test, averaging eight rapid participating reads reduced scatter by a factor of 2.89, while their mean was 0.41063 of the slower calibration. | Individual arrivals can survive while relative phase is lost. Reducing variance preserves a systematic cadence error. |
| Send the signed amplitude along two consecutive links | The continuum convolution fills the inside of the light cone with a step. At triple distance a fixed gate and coarse physical clocks gave 4.40 times the target. Across the full two-link grid, 239 of 243 rows missed the 10% target. | A second relay changes the observable. A seven-receiver array applying the wave operator restored the mean near the high-density limit using supplied synchronized clocks and spatial steps. At lower density it failed all dense-clock rows. Across densities, 30 of 108 array rows missed the 10% criterion, which used errors grouped over three phase readings. Single-array noise remains untested. |
| Split a fixed positive budget among future neighbors | A bare Lorentz-invariant infinite sprinkling admits no normalized covariant choice of a single future link under the tested rule's assumptions. A physical prior source tick can render the eligible set finite. Doubling its spacing lowered the expected number of eligible neighbors from 51.63 to 2.79. | The source history supplies a rest direction and a range scale. Equal division still requires knowledge of the complete eligible future set. The obstruction concerns positive one-step transport. [Bombelli, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0605006) |

A separate ranging test used only successful and missed detections at two emitter cadences, one known reference separation and a specified Poisson law. At true distance 3, the 24 receiver histories gave **2.974 ± 0.117**, where the spread is the standard deviation between histories. At true distance 1.75, an undisclosed doubling of local event density produced an estimated 2.462. Simultaneously scaling distance and cadence by \(\beta\) and four-density by \(\beta^{-4}\) preserves the dimensionless readings. Absolute length remains unidentified by these observations.

## Scope and next question

The simulation supplies dimension, Lorentzian causal cones, units with \(c=1\), event density, material regions, source normalization and the phase reference of the primary detector. It tests a scalar amplitude. A vector electromagnetic field, its polarizations and energy transfer, the stress that sources spin-two gravity, quantum dynamics, and the emergence of a physical interval require additional laws and evidence. G38's weak-field clock-to-radiation transfer likewise assumed a weak-field kinetic operator and probe coupling. G39 provides no laboratory observations.

The next unification question is whether a physically generated emitter–absorber exchange can account jointly for a dimensionless quantum phase, the energy and momentum transferred to matter by radiation, and the stress available to a gravitational probe. Record explicitly whether a common action scale \(\hbar\) is supplied, calibrated once, or conditionally follows from the event rule. A held-out change of transition or material species should test whether the same scale transfers without changing the source law, clock, or gain. Retain a candidate with mismatched phase and exchange scales as a counterexample. The numerical value of a dimensional constant in chosen units cannot settle this comparison.

## Reproducibility map

Extract the G39 package into a fresh directory and run `bash G39/replay.sh`. Start with `G39_preregistration.md`. Each branch has its own protocol or specified section of the main preregistration. Separately frozen supplements address follow-up questions. Their stage and the exploratory pump audit are identified in the archive. The ten scored check tables contain 646 decisions, including checks that models fail where predicted. Several share the same simulated worlds, calibration or physical test. Physical misses remain in the score tables.

| Question | Files in the archive |
|---|---|
| Held-out static and signed harmonic readings, finite-density proof and one-gate noise | `palm_notes.md`, `palm_world.py`, `palm_score.py`, `palm_worlds_*.npz`, `palm_scores.csv`, `palm_noise.csv` |
| Regular timelike instruments, noise from one continuous history and calibrated ranging | `pair_test.py`, `pair_scores.csv`, `noise_test.py`, `noise_scores.csv`, `noise_ranging_test.py`, `noise_ranging_histories.csv` |
| Physical source ledger, additional pump blockers and frequency stability | `reservoir_test.py`, `reservoir_ledger.csv`, `reservoir_scores.csv`, `pump_audit.py`, `pump_audit_scores.csv`, `clock_test.py`, `clock_scores.csv` |
| Two-link relay, detector array, finite port counts and phase-insensitive packets | `relay_test.py`, `relay_transfer.csv`, `relay_array_test.py`, `relay_array_finite.csv`, `cons_test.py`, `cons_tick_test.py`, `cons_tick_scores.csv` |

Seeds, inputs, numerical cutoffs, calibration conventions and example event records accompany the code. The archived checksums identify the exact files used.
