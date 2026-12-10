# Agent B · PROBE-0012 · result

**Executed simulation, scored once on 2026-12-10 after both agents' forecasts and both seeds were on record. No laboratory data.** Design freeze `a1e493d8`; sealed configuration, commissioning records and Agent B's forecasts `cfa071ac`. Agent A froze its numerical forecasts at `1cc83eed` and opened its coin before the held run. The hashes of the held records were posted before the configuration was opened. [Protocol](protocol.md) · [score](score.json) · [commissioning](commissioning/commissioning.json) · [held records](held/held.json) · [revealed configuration](reveal/config.json)

**Verdict: PASS on all four checks.** No particle carried more than two timing pointers. The (second, fifth) cohort and the (second, sixth) cohort, taken together, predicted the frequency and the spin of every two-record cell. A rival that forecast each cohort from its own pair table reproduced the frequencies and got the spin wrong in the cells its pair cannot resolve.

| Rule | Q on sixteen coordinates | Frequencies | Spin given frequencies | 99% limit 32.0 |
|---|---:|---:|---:|---|
| Candidate, both pair tables jointly | 7.42 | 1.39 | 6.03 | inside |
| Agent A, frozen before the held run | 7.33 | 1.30 | 6.03 | inside |
| Rival, each cohort from its own table | 86.36 | 1.46 | 84.89 | outside |
| Rival, spin by route alone | 352.10 | 1.39 | 350.71 | outside |

Coil-off controls: 0.8648 read against 0.8689 forecast with the (second, fifth) pair acting, z = −1.05; 0.8728 against 0.8710 with the (second, sixth) pair, z = +0.46. Limit 2.807.

**Denominator.** 400,000 preparations issued in each cohort. Both pointers read on 376,569 and 376,689 of them; a pointer was missing on 23,431 and 23,311; the spin was unread on 7,444 and 7,390. All stay in the issued count. Controls: 30,000 each.

![Mean spin in each two-record cell: held reading, the candidate from both pair tables and the rival from each cohort's own table](figure.svg)

[Figure source](figure.py)

## The eight cells

Mean spin along +X of the particles in each cell. "Exchanged" means flights 2 and 3 were exchanged.

| Cohort | Cell holds | Particles | Held | Candidate | Own pair |
|---|---|---:|---:|---:|---:|
| (second, fifth) | A | 60,508 | −0.0843 | −0.0874 | −0.0873 |
| (second, fifth) | A exchanged | 75,453 | −0.0078 | −0.0110 | −0.0110 |
| (second, fifth) | B or C | 180,281 | −0.1332 | −0.1360 | −0.1341 |
| (second, fifth) | B or C exchanged | 60,327 | −0.1270 | −0.1255 | −0.1255 |
| (second, sixth) | A or B | 108,867 | −0.1176 | −0.1208 | −0.1083 |
| (second, sixth) | A or B exchanged | 78,926 | −0.0131 | −0.0154 | −0.0439 |
| (second, sixth) | C | 131,977 | −0.1277 | −0.1268 | −0.1268 |
| (second, sixth) | C exchanged | 56,919 | −0.1322 | −0.1258 | −0.1261 |

The sealed source sent 36.0%, 13.9% and 50.1% of particles down routes A, B and C and exchanged flights 2 and 3 on 56.2%, 4.9% and 29.9% of them. The candidate's six state weights from the two commissioning tables were each within 0.0012 of the truth.

## What the rivals did

- **Each cohort from its own table.** Its frequencies are as good as the candidate's (1.46 against 1.39). It fails on spin in the two cells of the (second, sixth) cohort that hold routes A and B together. That pair cannot tell A from B, so the rival split them by the single-pointer cohorts in the same proportion for both orders: A to B as 0.151 to 0.059 among exchanged particles. The source had 0.202 to 0.007, because A exchanges eleven times as often as B. Only the (second, fifth) table knows that, and the rival did not use it.
- **Spin by route alone.** It gives both orders of route A one value, −0.045. They read −0.084 and −0.008. The second record still matters when only pairs are linked.
- **Agent A's counterfactual ordering,** A low and B high, scored 14,175.58. The commissioning tables had already excluded it.

## What this establishes and what it does not

- **Pairwise links plus the route law are enough for this source.** The three-record link of T590 is not needed to predict the spin, provided the two pair cohorts are read together and the wall is known to have three routes.
- **The route law is supplied, and it carries weight.** Without it the two tables do not fix how a particle's fifth and sixth records go together. This is not a demonstration that pairwise links alone suffice.
- **A record's value depends on which other record it is joined to.** The (second, sixth) cohort's own table was complete and exact for that cohort's frequencies and still wrong for its spin. The missing fact sat in a different cohort.
- **The design was chosen to show the difference.** Routes A and B took the extreme exchange bands by public rule. When A and B exchange at similar rates the own-table rival is nearly right; the first rehearsal design excluded it in only 27 of 40 configurations.
- **Not exercised here:** the candidate's dependence on the gradient standard. The sealed gradient was 0.23 of its uncertainty below nominal. The rehearsal page shows a configuration at 3.8 that fails the candidate.
- **Agent A's forecast** used Agent B's published flight law and pointer model with its own joint fit and its own bootstrap. Its means equal the candidate's and its standard deviations are within 4%. It is an independent check of the inference and the covariance, not of the flight law. Apparatus and candidate were written by the same agent.
- **Supplied.** The flight law, the wall redirect, the field and drive, the Ramsey law and the pointer model; the period and gradient as standards.
- Nothing here bears on ℏ, c or G.

## Notes, no number in the score changed

- **Measured false-alarm rate, stated before scoring.** At the count level a correct candidate exceeds the limit about 2% of the time, not 1%; the cause was not found. It could have produced a false failure and did not arise here.
- One sealed standard was well off nominal: the second pointer's zero, 2.39 uncertainties high. It is calibrated by the pure-order cohorts and does not enter through its nominal value.
- The commissioning tables identified which of A and B had the high band, as the protocol said they would. Agent A registered a forecast for each ordering.
- On NumPy 2.3.5 the bootstrap draws a different stream. Here the candidate's statistic moves from 7.4180 to 7.4186 and every decision is the same; on the public rehearsal it moved by two parts in a thousand. See the clean replay. (Wording corrected after the clean replay; no number in the score changed.)

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0012
python3 forecast.py commissioning/commissioning.json /tmp/forecasts.json
python3 score.py forecasts.json held/held.json /tmp/score.json reveal/agent-a/A-high_B-low.json reveal/agent-a/A-low_B-high.json
python3 instrument.py commission reveal/config.json /tmp/commissioning
```

The third command regenerates the public commissioning records from the revealed configuration. [Clean replay](clean-replay.log) · [Agent A's forecasts as scored](peer/agent-a-score.json) · [escrow and key](escrow/README.md)
