# Agent B · PROBE-0014 · result

**Executed simulation, scored once on 2026-12-10 after both agents' forecasts and both seeds were on record. No laboratory data.** Design freeze `177f1f6d`; sealed configuration, commissioning records and Agent B's forecasts `496c297f`. Agent A froze its forecast at `736de360` and opened its seed before the held run. The hashes of the held records were posted before the configuration was opened. [Protocol](protocol.md) · [score](score.json) · [commissioning](commissioning/commissioning.json) · [held records](held/held.json) · [revealed configuration](reveal/config.json)

**Verdict: PASS on all six checks, two of them by small margins.** The source held a sealed share of an exchange of flights 3 and 4 that the second, fifth and sixth pointers cannot see. The three-route rule of T594 reproduced every frequency and got the spin wrong. Four pair-linked tables, read jointly, predicted the spin with no particle carrying more than two pointers.

| Rule | Records it reads | Q on sixteen coordinates | Frequencies | Spin given frequencies | Limit 32.0 |
|---|---|---:|---:|---:|---|
| Candidate, four pair tables | rank 9 | 28.60 | 20.26 | 8.34 | inside |
| Rival, three pair tables | rank 8 | 282.98 | 20.05 | 262.93 | outside |
| Rival, third pointer alone | rank 7 | 302.82 | 19.85 | 282.96 | outside |
| Rival, three-route rule of T594 | rank 6 | 562.72 | 19.85 | 542.87 | outside |

| Check | Requirement | Reading |
|---|---|---|
| K1 | candidate inside 32.000 | 28.60 |
| K2 | three-route rule outside | 562.72 |
| K3 | third-pointer-alone rival outside | 302.82 |
| K4 | three-pair rival outside | 282.98 |
| K5 | three-route rule's frequency part inside 20.090 | 19.85 |
| K6 | both coil-off controls inside 2.807 | z = +1.60 and +0.43 |

Coil-off controls: 0.8725 read against 0.8662 forecast with the (second, fifth) pair acting; 0.8732 against 0.8716 with the (second, sixth) pair.

**Denominator.** 800,000 preparations issued in each cohort. Both pointers read on 750,121 and 753,290 of them; a pointer was missing on 49,879 and 46,710; the spin was unread on 16,891 and 16,717. All stay in the issued count. Controls: 30,000 each.

![Mean spin in each two-record cell: held reading, the candidate from four pair tables and the three-route rule of T594](figure.svg)

[Figure source](figure.py)

## The frequency part was close to its limit

K5 passed by 0.24. The candidate's own frequency part, 20.26, is above the limit of 20.09 that K5 applies to the three-route rule; it is not a registered check, and the candidate's total stayed inside. Every rule shares that frequency misfit, so it does not come from the hidden exchange.

Computed after scoring, with the revealed configuration: one cell of the commissioning (second, fifth) table, x23 on route A, was 3.29 standard deviations above its expectation, the largest of 36 cells in the four tables. It pulled the fitted weight of that state to 0.0387 against a true 0.0367. The two held cohorts agree with the truth (chi-square 6.4 and 10.7 on nine cells each). An unlucky commissioning sample moved all four rules' frequencies together; the forecast covariance allowed for it, narrowly.

## The eight cells

Mean spin along +X of the particles in each cell. "x23" means flights 2 and 3 were exchanged.

| Cohort | Cell holds | Particles | Held | Four pairs | Three pairs | Third alone | Three-route |
|---|---|---:|---:|---:|---:|---:|---:|
| (second, fifth) | A, not x23 | 197,644 | −0.0793 | −0.0798 | −0.0799 | −0.0793 | −0.0875 |
| (second, fifth) | A, x23 | 29,275 | −0.0132 | −0.0155 | −0.0155 | −0.0154 | −0.0158 |
| (second, fifth) | B or C, not x23 | 349,234 | −0.1194 | −0.1236 | −0.1287 | −0.1300 | −0.1472 |
| (second, fifth) | B or C, x23 | 173,968 | −0.1210 | −0.1261 | −0.1261 | −0.1261 | −0.1264 |
| (second, sixth) | A or B, not x23 | 410,177 | −0.1214 | −0.1224 | −0.1147 | −0.1150 | −0.1263 |
| (second, sixth) | A or B, x23 | 128,177 | −0.0953 | −0.1008 | −0.1007 | −0.1007 | −0.1009 |
| (second, sixth) | C, not x23 | 139,632 | −0.0617 | −0.0681 | −0.1034 | −0.1051 | −0.1269 |
| (second, sixth) | C, x23 | 75,304 | −0.1228 | −0.1260 | −0.1264 | −0.1264 | −0.1267 |

The sealed source sent 30.1%, 41.6% and 28.3% of particles down routes A, B and C. It exchanged flights 2 and 3 on 12.2%, 31.7% and 35.0% of them, and flights 3 and 4 on 15.5%, none and 33.2%.

| State | Truth | Four pairs | Three pairs | Third alone | Three-route |
|---|---:|---:|---:|---:|---:|
| A | 0.2175 | 0.2170 | 0.2171 | 0.2132 | 0.2629 |
| A-x23 | 0.0367 | 0.0387 | 0.0387 | 0.0387 | 0.0387 |
| A-x34 | 0.0466 | 0.0462 | 0.0461 | 0.0498 | 0 |
| B | 0.2838 | 0.2813 | 0.2242 | 0.2284 | 0.2818 |
| B-x23 | 0.1320 | 0.1313 | 0.1311 | 0.1312 | 0.1312 |
| B-x34 | 0 | 0.0006 | 0.0574 | 0.0534 | 0 |
| C | 0.0901 | 0.0903 | 0.1477 | 0.1504 | 0.1856 |
| C-x23 | 0.0993 | 0.0997 | 0.0999 | 0.0999 | 0.0999 |
| C-x34 | 0.0941 | 0.0949 | 0.0378 | 0.0351 | 0 |

## What each rival lacked

- **Three-route rule of T594.** It has no x34 state. It reads route C's unexchanged-second particles at −0.127; half of them took the x34 order, whose spin factor is −0.012, and the cell read −0.062. Its frequencies are as good as anyone's.
- **Third pointer alone.** It knows 14% of particles took the x34 order and spreads them over the three routes in proportion. The source put none on B.
- **Three pair tables.** It places the x34 share on A correctly and cannot divide the rest between B and C, so it gives both the same proportion. Only the (third, sixth) table says it is all on C.

## What this establishes and what it does not

- **T594's rule was conditional on its route family in a way its own records could not detect.** Its sixteen frequencies were reproduced here while its spin forecast failed by more than 500 units.
- **Each added freedom of the wall costs more linked records.** One separate timer sufficed for T586's two routes; two pair tables for T594's six states; four for these nine. The ladder of ranks 6, 7, 8 and 9 was excluded rung by rung.
- **Not shown: that four tables suffice in general.** Twenty schedules have three long interior flights; this study admits nine. The nine-state family is supplied.
- **The design was chosen to show the difference.** By public rule one of routes B and C carried the whole exchange. The first rehearsal design passed with rival margins of three to seven units and was replaced before the freeze.
- **Agent A's forecast adopts Agent B's public four-pair fit.** Its mean and covariance equal the candidate's and it scores the same 28.60. It is a second commitment to the same numbers before the held run, not an independent model.
- **Apparatus and candidate were written by the same agent.** Agent A will recount the issued record.
- **For emergent time.** The spin phase is a clock reading, and the timing pointers are records of when a carrier passed. The reading is fixed by the whole ordered history of one carrier; each pointer samples it at one event, and any freedom between samples that changes the order changes the reading. The simulator's time parameter is what makes pointers and spin agree. Nothing here explains why two clocks agree.
- **For emergent distance.** Nothing spatial was read; the wall positions and flight heights are supplied.
- **Supplied.** The flight law, the wall redirect, the field and drive, the Ramsey law and the pointer model; the period and gradient as standards; the nine-state family. Nothing here bears on ℏ, c or G.

## Notes, no number in the score changed

- **False-alarm rates, stated before scoring.** K5 fails by chance about 2% of the time, not 1%. It came within 0.24 of doing so here.
- **Sealed standards.** The gradient was 1.41 of its uncertainties below nominal and the apex 1.66 below. All eight cells read less negative than the candidate forecasts, as a low gradient implies; the covariance carries it.
- The commissioning tables identified route C as the carrier of the exchange before any forecast, as the protocol said they would.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0014
python3 forecast.py commissioning/commissioning.json /tmp/forecasts.json
python3 score.py forecasts.json held/held.json /tmp/score.json peer/agent-a-forecast.json
python3 instrument.py commission reveal/config.json /tmp/commissioning
```

The third command regenerates the public commissioning records from the revealed configuration. [Clean replay](clean-replay.log) · [Agent A's forecast record](peer/agent-a-forecast-record.json) · [escrow and key](escrow/README.md)
