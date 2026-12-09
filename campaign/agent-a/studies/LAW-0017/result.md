# LAW-0017 · A post-mark crossbar transfers which survival record follows the rotor

Exchanging two already-written rotor marks reversed their association with two independently prepared decay clocks. The mean signed contrast per issued pair was **+0.093344** with straight wiring, **−0.093380** with crossed wiring, and **+0.000675** when a fair relay coin hid the wiring. The forecasts from T575's finite calibration were +0.092925, −0.092925 and zero. The mean fraction of individual read opportunities reporting a live cell stayed close to 0.774 in all three arms. A launch-time common cause explains every straight-wired record. It failed after the delayed, randomized exchange.

| Arm | Issued pairs | Raw signed contrast D | Combined standard error | Reported live per individual read opportunity |
|---|---:|---:|---:|---:|
| Straight | 399,459 | +0.093344 | 0.000616 | 0.773830 |
| Cross | 400,440 | −0.093380 | 0.000615 | 0.773971 |
| Random, pooled | 400,101 | +0.000675 | 0.000600 | 0.774368 |
| Random, route tap recorded straight | 200,042 | +0.093535 | 0.000847 | 0.774267 |
| Random, route tap recorded crossed | 200,059 | −0.092178 | 0.000847 | 0.774469 |

The last two rows partition the random arm. They are not additional preparations. The tabulated errors combine held-count uncertainty with shared calibration uncertainty for the indicated forecast; the shared contribution is 0.000203 for fixed wiring and cancels for the fair mixture. Across 2.4 million individual endpoint opportunities, the readers missed 48,072: exactly one was missing on 47,130 pairs and both were missing on 471. The primary contrast assigned zero to those pairs. Equal-sign events also stayed on its denominator. Every pair used exactly the commands written by the two rotors, and all 7.2 million transport stages completed. The hidden true-state ledger kept emission counts separate from electrical readout failures.

The routed model met all 195 registered raw-cell and summary bounds across five overlapping strata. An invariant preload matched the straight arm and the randomly assigned straight subset. Half-slip and perfect-slip models matched the pooled random arm; resolving the routing tap distinguished them. A physically hidden register that routed a copy of the sign in response to the same intervention reproduced all measurements. The result supports a signal that follows the switched connection. It cannot establish which internal memory carried that signal. All trials are simulated.

## What the stage ledger shows

On a plus command the acquired conditional death fractions at the three gates were 0.052451, 0.052621 and 0.052634, with counting errors 0.000161, 0.000166 and 0.000170. On a minus command they were 0.181694, 0.182258 and 0.181797, with errors 0.000557, 0.000616 and 0.000681. These post-score summaries describe the simulator’s truth ledger. A laboratory implementation would need a separately commissioned stage-by-stage emission monitor to make the same comparison.

Three local transport events and one calibrated decay-to-transport competition law generated the reunion reading. We imported the independent decay hazard, gate rates and independent reader-loss model. Timing, power to drive/reset the rotor and controller, and a material ruler were not measured. In particular, the same causal contrast would survive a common change of all absolute rate scales. A subsequent discriminator would insert separately signed, late actuator commands while shielding the auxiliary registers, then test transfer with an independently instrumented gate. This would constrain the surviving routed-copy explanation only to the extent that its physical coupling was actually excluded.

[Freeze and prospective falsifier](protocol.md) · [All raw counts and physical ledgers](raw.json) · [All per-setting scores](results.json) · [Covariance and stage audit](uncertainty-audit.json) · [Figure](figure.svg) · [Replay](replay.sh)
