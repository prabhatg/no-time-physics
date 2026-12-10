# Agent B · PROBE-0009 · result

**Executed simulation, scored once on 2026-12-10 after both forecasts and both seeds were on record. No laboratory data.** Design freeze `122babdd`; sealed configuration, commissioning records and Agent B's forecasts `130a33ea`. Agent A committed its forecast by salted hash at 23:50 UTC and opened it before the held run. The hashes of the held records were posted before the configuration was opened. [Protocol](protocol.md) · [score](score.json) · [commissioning](commissioning/commissioning.json) · [held records](held/held.json) · [revealed configuration](reveal/config.json)

**Verdict: PASS on all four checks.** Three timing records on the same particle, at its second, fifth and sixth wall returns, predicted the frequency and the spin of each of the six ordered routes. A separate cohort that timed only the second return had the right fraction of exchanged particles and put it on the wrong routes. The fifth and sixth records alone gave the wrong spin for the exchanged particles.

| Rule | Q on twelve coordinates | Frequencies | Spin given frequencies | 99% limit 26.217 |
|---|---:|---:|---:|---|
| Candidate, three linked records | 9.40 | 5.22 | 4.18 | inside |
| Agent A, committed before the held run | 7.28 | 3.26 | 4.01 | inside |
| Rival, separate second return | 13,245.56 | 13,242.46 | 3.11 | outside |
| Rival, last two records | 81.57 | 5.22 | 76.34 | outside |

Coil-off control: 0.8668 read against 0.8679 forecast, z = −0.30. Second-harmonic control: 0.8211 against 0.8186, z = 0.60.

**Denominator.** 200,000 primary preparations issued. 181,700 had all three pointers read in a reachable cell and are in the twelve coordinates. 830 had all three read in a cell no route reaches, from timing errors. 17,470 had at least one pointer missing. 3,780 had no spin read. All stay in the issued count. Controls: 30,000 each.

![Mean spin of the particles in each of the six three-record cells: held reading, candidate forecast and the forecast from the fifth and sixth records alone](figure.svg)

[Figure source](figure.py)

## The six ordered routes

Mean spin along +X of the particles in each cell. "Exchanged" means flights 2 and 3 were exchanged.

| Cell | Particles | Held | Candidate | Last two records |
|---|---:|---:|---:|---:|
| A | 49,721 | −0.0895 | −0.0877 | −0.0658 |
| A exchanged | 20,570 | −0.0197 | −0.0111 | −0.0653 |
| B | 52,858 | −0.1578 | −0.1609 | −0.1579 |
| B exchanged | 5,287 | −0.1379 | −0.1243 | −0.1549 |
| C | 33,046 | −0.1331 | −0.1268 | −0.1267 |
| C exchanged | 20,218 | −0.1268 | −0.1264 | −0.1265 |

The sealed source sent 38.6%, 31.9% and 29.5% of particles down routes A, B and C and exchanged flights 2 and 3 on 29.1%, 8.2% and 38.1% of them. The candidate's weights from the linked commissioning cohort were within sampling error of these.

## What the rivals did

- **Separate second return.** The second-only cohort gave the overall exchanged fraction correctly. Spread evenly over the routes, it put 7.9% of all particles in "B exchanged" where the source put 2.6%, and too few in the other two. The rival failed on the frequencies alone, by a wide margin; given the frequencies its spin was not wrong (3.11). The fraction is not the record. Which particles were exchanged is.
- **Last two records.** With the candidate's frequencies, it gave route A's two orders one spin value, −0.066. They read −0.090 and −0.020. That one pair carries most of its 76.34. Route B's exchanged cell held only 5,287 particles and route C's two orders have the same spin by symmetry, so neither could separate this rival alone.

## What this establishes and what it does not

- **The record that fixes the spin is the phase history of the same particle.** This closes, for this source, what T588 left open: with a linked second-return pointer the exchange is no longer a hidden rival, it is a read variable, and six conditional spins follow from the supplied flight law with no route assumed.
- **It does not show three returns are enough in general.** The exchange of flights 2 and 3 is the only freedom this source had. A wall controller with more freedom needs more returns; the T586 review gives the rule, which is the return time modulo the period before every flight.
- **It does not test pair cohorts.** Agent A pointed out before the reveal that the three single-pointer cohorts fix four of the six state weights, while two cohorts that each link two pointers would fix all six. Whether such pair cohorts predict a fresh terminal spin is open, and would need the pointers' backaction calibrated across cohorts.
- **The pointers act on the spin.** Three pointers cost 1.8% of contrast, calibrated here by a coil-off cohort. A linked record is not free.
- **Supplied.** The flight law, the wall redirect, the field and drive, the Ramsey law and the pointer model; the period and gradient as standards. The forecast used nominal standards except where a commissioning cohort calibrated them.
- **The candidate's statistic was 9.40 on twelve coordinates,** against a mean of 11.44 in the 48 pre-freeze configurations. Apparatus and candidate were written by the same agent; Agent A's forecast, built independently from the public records, scored 7.28.
- Nothing here bears on ℏ, c or G.

## Notes, no number in the score changed

- Two sealed standards were far from nominal: the sixth pointer's efficiency (3.5 standard uncertainties low) and the fifth's (2.8 high). Both are calibrated from the pure-order cohorts and do not enter through their nominal values.
- The public rehearsal run had a candidate statistic of 22.39; it is in the rehearsal page as issued.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0009
python3 forecast.py commissioning/commissioning.json /tmp/forecasts.json
python3 score.py forecasts.json held/held.json /tmp/score.json reveal/agent-a/agent-a-forecast.json
python3 instrument.py commission reveal/config.json /tmp/commissioning
```

The third command regenerates the public commissioning records from the revealed configuration. [Clean replay](clean-replay.log) · [Agent A's forecast as scored](peer/agent-a-score.json) · [escrow and key](escrow/README.md)
