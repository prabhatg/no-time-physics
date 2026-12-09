# Theory after B192

Three finite thermal preparations have identical single-site occupation probabilities (one half at each site) and exactly two energy quanta. After a complete forward–reverse heat word, the X_A−X_B reading per issue was **0.039890357** for adjacent pairs and **0.021552622** for the outer-pair preparation. Any deterministic forecast with just the common four one-site means must miss at least one by **0.009168867**. These same runs also differed among returned records: their conditional clock differences were 0.115201849 and 0.087217178. Return selection explains part of the per-issued separation.

| Experiment | Most separated held-out case | Measurement | Rival minus measurement | Units |
|---|---|---:|---:|---|
| [T505 · Two-clock polarization difference at heat return](../experiments/T505/result.md) | outer-pair | 0.0215526224 | +0.0114485553 | polarization |
| [T506 · Joint transverse spin record at a heat echo](../experiments/T506/result.md) | strong-filter | 0.131912617 | -0.0435418236 | polarization product |
| [T507 · Entanglement witness conditioned on an autonomous heat word](../experiments/T507/result.md) | adjacent-pair | 0 | +0 | negativity per issue |
| [G568 · Pair-preparation memory in a terminal ruler](../experiments/G568/result.md) | strong-filter | 0.825941255 | -0.235741713 | mark units |
| [G569 · Endpoint information stored in two boundary marks](../experiments/G569/result.md) | outer-pair | 0.137343389 | +0.0583330666 | nats per issue |

All reported means use the entire issued population; each registered preparation has probability mass one. The five observables use the same seven simulated preparations. The code sums probability weights over allowed histories by two numerical methods. An ideal watchdog and finite hop budget can prevent return. Each signed score table also reports the completed, missed and exhausted fractions.

The independent loaded tip averaged **3.921291278**, **3.996179981**, and **4.022299511** marks on returned adjacent, alternating and outer-pair preparations, respectively. Their unconditional complete-record probabilities were 0.346264902, 0.287609936 and 0.247114420. Two-qubit negativity was zero on every registered preparation, including the strong-filter case, even though the nonzero X_A X_B signal responded to source pairing. As a labeled post-score analyzer check, applying the same partial-transpose routine to a unit-weight Bell state returned 0.5. The null cannot exclude entanglement for individual paths discarded by the coarse return selection or for different interactions.

## What changed

Predicting both clock readings requires information beyond the four one-site means. The half-separation gives the minimum possible worst-case error for a predictor restricted to these common inputs. Supplying the pair populations suffices for the density-matrix calculation to predict both clock and material readings. These comparisons leave open which smaller set of pair statistics would also suffice. The surviving classical-mixture explanation for the unobserved entanglement motivates changing the information channel itself.

## Overturning observation and next comparison

A measured clock or ruler difference for preparations with identical supplied pair populations, instrument calibrations and stopping rules would challenge the sufficiency of those inputs. Next couple a reversible qubit pointer to each signed heat transfer. A reused pointer and a fresh one per event have the same single-hop tomography; the heat return can distinguish whether the pointer retains phase between hops.

The simulator supplies a clock Hamiltonian, a common continuous-time Markov generator, angular frequency and rate calibrations, apparatus geometry, elastic mark scale and a specific local quantum jump instrument. There is no external measurement in these tables.

[Trace the results to protocols, scores and original archives](B192.md) · [Previous theory checkpoint](theory-after-B191.md)
