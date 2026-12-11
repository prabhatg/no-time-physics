# PROBE-0031 · synthetic rehearsal

No published value is used. Seven invented states (four atomic, two nuclear, one particle) with relative uncertainties from 0.2% to 5%, and one control state with pure dephasing. `python3 rehearsal/make_synthetic.py <out dir> [draws]` · [summary of 300 draws per world](out/summary.json).

| World | PASS | FAIL-BELOW | FAIL-ABOVE | UNRESOLVED | What it shows |
|---|---|---|---|---|---|
| claim true | 296 | 3 | 1 | 0 | false alarms near 1%, as seven states at 0.1% two-sided each give |
| broadening of 3% left in every width | 0 | 0 | 300 | 0 | seen |
| nuclei wider by 5% | 258 | 0 | 42 | 0 | **mostly not seen:** the nuclear states are too coarse |
| atoms narrower by 3% | 0 | 300 | 0 | 0 | seen |
| one primary state with pure dephasing | 0 | 3 | 297 | 0 | seen |
| **widths computed from the lifetimes** | 300 | 0 | 0 | 0 | **passes, and is flagged as too consistent in 300 of 300**; only the register can exclude it |
| uncertainties missing on the widths | 0 | 0 | 0 | 300 incomplete | |
| only atoms reached | 0 | 0 | 0 | 300 incomplete | |
| every uncertainty near 40% | 0 | 0 | 0 | 300 insensitive | |

The control state is flagged in every draw of every world. Verdict tallies are identical on Python 3.11.18.

**What the scorer cannot do, said before any data:** tell a measured width from one that was computed from the lifetime, except by its suspicious consistency; see a sector-wide factor smaller than that sector's uncertainties; say anything about the quantum of action from frequency rows.
