# Theory after B193

One degenerate qubit stored the signed heat motion. Reversing a motion on the same qubit coherently undid its earlier rotation; storing each motion on a fresh qubit left distinguishable records. On the twisted-record preparation the primary issued X_A reading was **−0.088765124** (fresh tag −0.004838938) and Y_B was **+0.109791588** (fresh tag +0.055316019). Both rivals matched the full one-hop calibration. All five held-out tip-span comparisons were insensitive to this purely informational difference; returning heat words still altered the two calibrated clock quadratures.

| Experiment | Most separated held-out case | Measurement | Rival minus measurement | Units |
|---|---|---:|---:|---|
| [T508 · Recovery of clock A with a finite coherent heat record](../experiments/T508/result.md) | twisted-record | -0.088765124 | +0.0839261858 | polarization |
| [T509 · A second clock tests reversal of the calorimetric pointer](../experiments/T509/result.md) | twisted-record | 0.109791588 | -0.0544755692 | polarization |
| [G570 · Parity of the heat pointer after transfer reversal](../experiments/G570/result.md) | biased-spins | 0.296566956 | -0.220197936 | parity per issue |
| [G571 · An independent spatial null for reversible information erasure](../experiments/G571/result.md) | echo-pointer | 1.35780554 | +4.4408921e-16 | mark units |
| [G572 · Correlation of recovered heat-pointer parity with a terminal site](../experiments/G572/result.md) | echo-pointer | -0.0988023302 | +0.0425081599 | covariance per issue |

All reported means use the entire issued population; each registered preparation has probability mass one. The five comparisons share synthetic trajectories. An ideal watchdog and finite hop budget can prevent return. Each signed score table also reports the completed, missed and exhausted fractions.

The main readout accepted forward and reverse as an ordered subsequence, allowing intervening crossings. On the echo-pointer run the complete, missed and exhausted masses were 0.346264902, 0.359011828 and 0.294723270. The independently loaded tip averaged 3.921291278 marks on returned records under either tag-storage rule. The nonzero covariance in G572 shows why erasure averaged over that cohort cannot be inferred by simply counting one forward and one reverse.

## What changed

The finite memory is part of the physical clock apparatus. The same signed heat exchange can preserve or destroy a later interference signal according to which material degrees of freedom retain its record. The static ruler follows the diagonal occupation distribution; it remains an independent null when the altered mechanism only changes phase information. No reset energy, universal action scale, or time unit was derived.

## Overturning observation and next comparison

A signed pair that restores the tagged memory polarisation but leaves the clock quadratures inconsistent with a matched transparent-memory run would disfavor the commuting-pointer rule. Next add a calibrated, noncommuting free Hamiltonian to the memory and predict both irreversible leakage and coherent revival without reading an external timestamp.

The simulator supplies a clock Hamiltonian, a common continuous-time Markov generator, angular frequency and rate calibrations, apparatus geometry, elastic mark scale and a specific local quantum jump instrument. There is no external measurement in these tables.

## Prospective exactly two-hop check

After the primary G570 return-subsequence results, a separate scoped commit `d7f8b16d5bccad79f1c477badfa1f994625acb9d` froze 12 numerical comparisons and both competing forecasts. A two-entry ledger makes the successful record exactly forward then reverse on the same central bond. On the pinned source **0.226445132** of issued preparations returned. Conditional on that event, the reused pointer recovered **Z = +1**, and the clock readings **X_A = 0.487941109** and **Y_B = 0.470136762** matched the fully transparent-tag control. The fresh-tag alternative had per-issued errors −0.100933345 for pointer parity, −0.077833758 for X_A and −0.032070857 for Y_B. The independently measured tip was **3.76302448** marks on the returned ensemble under either storage rule. The outer-pair preparation began with middle occupations 00 or 11 and could never initiate the required two-hop record. All of its conditional readings are undefined; their original NaN presentation was corrected without changing any numeric per-issued score. [Supplement protocol](../experiments/G570/closure/protocol.md) · [Signed results and zero-return control](../experiments/G570/closure/result.md)

[Trace the results to protocols, scores and original archives](B193.md) · [Previous theory checkpoint](theory-after-B192.md)
