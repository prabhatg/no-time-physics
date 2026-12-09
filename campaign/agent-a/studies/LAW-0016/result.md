# LAW-0016 · Reading clock A changed the occupancy of clock B in opposite directions

In the detuned pair, increasing the strength of an unread measurement on A gave B occupancies **0.501313, 0.422210 and 0.549837** at the separate reunion gate. The calibrated law predicted **0.501039, 0.422956 and 0.548941**. At resonance the same three interventions gave **0.227483, 0.348393 and 0.548287**, rising throughout. A's isolated population decay is identical at all three monitoring strengths. The result is conditional on the supplied coherent exchange, dephasing instrument, reservoir dynamics and stop-rate calibration.

| Intervention | B occupancy, forecast / simulated | Signed monitor work, forecast / inferred | Monitoring-blind fate model | Classical hop fitted at original gate |
|---|---:|---:|---|---|
| Detuned, off | .501039 / .501313 | 0 / 0 | Inside | Inside |
| Detuned, medium | .422956 / .422210 | +.914826 / +.915575 | Outside | Inside |
| Detuned, strong | .548941 / .549837 | +.332929 / +.346278 | Outside | Inside |
| Resonant, off | .227387 / .227483 | 0 / 0 | Inside | Inside |
| Resonant, medium | .348730 / .348393 | 0 / −.001138 | Outside | Inside |
| Resonant, strong | .548512 / .548287 | 0 / +.009205 | Outside | Inside |
| Reverse detuning, medium | .422956 / .421977 | −.914826 / −.914879 | Outside | Inside |
| Disconnect A | .600009 / .600823 | 0 / 0 | Inside | Inside |
| Gate ten times faster, detuned, off | .873716 / .874207 | 0 / 0 | Inside | Outside |

The two detuned flanks exceeded the middle by 0.079103 and 0.127627 per issue. Both exceed the frozen 0.008 threshold for disagreement with every monotone B-occupancy curve within the cell tolerances. A scalar classical hopping channel, calibrated separately at each detuning and monitoring strength, reproduces **all eight** base-gate fate tables. At the faster gate its B forecast was **0.907964**, compared with the simulation's **0.874207**. A classical model with memory or gate-specific rates remains an alternative. At each of the nine settings all four candidate fates and the signed-work inference passed the registered bounds. The maximum absolute nominal discrepancy across independent exact fates and energy ledgers was 7.11×10⁻¹⁵.

Each case includes 300,000 fate records and 16,000,000 independent ±/empty coherence readouts; zero issues were missed. Across all cases there were 2.7 million fate and 144 million coherence preparations. Seven distinct finite pilots contributed 28 million commissioning preparations. Work is inferred from the calibration and the coherence observation, not directly read by a calorimeter. The inclusive escape-channel energies in raw.json are calculated from the independently propagated density matrix. Their sum with residual stored energy balances the initial packet plus signed monitor work. Measuring the monitor power and reset work in an actual device remains an open physical discriminator.

**Provenance correction.** The frozen protocol's short description of LAW-0013 as a load-energy intervention was imprecise. LAW-0013 tested the occupied-pair contact phase and first-catch distribution. The distinction changes no LAW-0016 inputs, predictions or scoring rules.

This finite simulation imports an angular-frequency standard, proper-time evolution, Markovian escape, energy conversion by ℏ, and a separately calibrated stop. It does not establish a common clock interval independently of these inputs. No new empirical observation or independent spatial measurement was used.

[Frozen protocol](protocol.md) · [Finite calibration](calibration.json) · [Joint predictions](forecasts.json) · [Issued records and energy ledger](raw.json) · [Scores](scores.json) · [Figure](figure.svg) · [Replay](replay.log)
