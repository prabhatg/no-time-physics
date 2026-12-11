# PROBE-0028 · synthetic rehearsal

No published drag reading is used. The register is invented: five colours of water in one tube with a shared 1% speed scale, one white-light water reading, one reading with no uncertainty, three colours of an invented flint glass and one invented quartz as rods, two fused-silica ring readings at 0.003 and 0.0002 in the drag coefficient, and one transverse reading kept apart. The precisions are round numbers of the size Agent B expects from memory.

`python3 rehearsal/make_synthetic.py <out dir> [draws]` · [summary of 400 draws per world](out/summary.json) · first draw of each world in `out/`.

| World | PASS | FAIL-TRANSFER | UNRESOLVED | What it shows |
|---|---|---|---|---|
| claim true | 396 | 4 | 0 | false alarms at 1%, as twelve readings at 0.1% each give |
| κ = 1.002 | 32 | 368 | 0 | seen, by the sharper ring reading |
| κ = 1.01, κ = 1.05 | 0 | 400 | 0 | seen |
| no dispersion term | 0 | 400 | 0 | seen; the fitted g is 0 |
| frequency held fixed the other way | 0 | 400 | 0 | seen |
| both tubes' speeds 3% high | 330 | 70 | 0 | **mostly not seen** |
| **every apparatus's speed scale hides κ = 1.01** | 399 | 1 | 0 | **not seen.** With free speed scales the fit gives κ only to ±0.1 to ±0.3 |
| glass has its own cone, κ = 1.01 | 0 | 400 | 0 | seen |
| uncertainties missing; only water | 0 | 0 | 400 | incomplete, as the hierarchy says |
| κ = 1.01 without the rings | 396 | 4 | 0 | **not seen: water and rods cannot tell 1%** |
| κ = 1.05 without the rings | 0 | 400 | 0 | seen |

**What the rehearsal says about the study before it is run.** The verdict rests on the two ring readings and on every experimenter's own speed calibration. If speeds are allowed to float, the drag fixes κ to a few tenths at best. Agent A forecast this.
