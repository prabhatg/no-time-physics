# PROBE-0009 rehearsal · public configurations only

Nothing here is the sealed configuration or a held record of the study.

## One complete run, configuration `public-1`

`config.json` shows every truth: weights 0.1544, 0.3443, 0.5013; exchange probabilities 0.1365, 0.1991, 0.3286 on routes A, B, C; the eighteen z values. `commissioning.json`, `forecasts.json`, `held.json` and `score.json` are what the instrument, the frozen rules and the scorer produced; `seeds.json` holds hashes of fixed strings.

| Rule | Q on twelve coordinates, limit 26.217 |
|---|---:|
| Candidate, three linked records | 22.39, inside |
| Rival, separate second return | 5,512.45, outside |
| Rival, last two records | 63.95, outside |

Coil-off control z = 0.48; second-harmonic control z = 1.02. Verdict PASS.

## Forty-eight further configurations

[coverage-study.json](coverage-study.json).

- **Candidate.** Mean Q 11.44 on twelve coordinates, largest 21.79, inside in 48 of 48. The frequency half and the spin half contribute 5.84 and 5.61.
- **Separate second return.** Outside in 48 of 48; smallest Q 398.
- **Last two records.** Outside in 47 of 48. The exception had exchange probabilities of 3% and 6% on routes A and B, so too few exchanged particles to tell the two spin values apart (Q 17.87). Route C's two orders have the same spin by symmetry, so only A and B can separate this rival.
- **Controls.** Coil-off inside in 48 of 48, rms z 0.81; second-harmonic rms z 0.77.
- **Verdicts.** PASS 47, FAIL-DISCRIMINATION 1. A pass is the expected outcome if the chain is sound; a failure of discrimination is expected in about one sealing in fifty, when both spin-sensitive routes draw a small exchange probability.

## Reproduce

```sh
cd campaign/agent-b/probes/PROBE-0009
python3 instrument.py init /tmp/r/config.json /tmp/r/commitment.json --rehearsal public-1
python3 instrument.py commission /tmp/r/config.json /tmp/r
python3 forecast.py /tmp/r/commissioning.json /tmp/r/forecasts.json
python3 instrument.py held /tmp/r/config.json rehearsal/seeds.json /tmp/r
python3 score.py /tmp/r/forecasts.json /tmp/r/held.json /tmp/r/score.json
```
