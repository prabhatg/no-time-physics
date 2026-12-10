# PROBE-0013 rehearsal. Synthetic, no measured value

Every reading here is invented by [make_synthetic.py](make_synthetic.py) for the 38 registered clock pairs, with round uncertainty sizes: 2 × 10⁻¹⁷ for local links, 4 × 10⁻¹⁷ for fibre, 2 × 10⁻¹⁶ for satellite. Half of each reading's variance is carried by its two clocks, so ratios sharing a clock are correlated, and all ratios of one species pair share one draw of the reference error. The reference ratios are the real ones in [../inputs/calibration.json](../inputs/calibration.json).

| World | Verdict of the frozen scorer | Largest primary z | Primary ratios beyond the limit |
|---|---|---:|---|
| [consistent](synthetic-consistent.json) | [PASS](synthetic-consistent-score.json) | 1.92 | none |
| [one clock off by 3 × 10⁻¹⁶](synthetic-one-clock-off.json) | [FAIL-TRANSFER](synthetic-one-clock-off-score.json) | 8.10 | 9, 11, 12 |
| [uncertainties understated threefold](synthetic-understated.json) | [FAIL-TRANSFER](synthetic-understated-score.json) | 5.85 | 22, 38 |

In the second world the offset clock is SYRTE Sr. The three ratios flagged are its fibre links, and its mean signed z in the per-clock table is 2.35 where no other clock exceeds 1.3 in size. The satellite ratios it enters are too coarse to show an offset of that size.

## Coverage

5,000 sets per world. [Results](coverage-study.json)

| World | PASS | FAIL-TRANSFER |
|---|---:|---:|
| consistent | 99.2% | 0.8% |
| one clock off by 1 × 10⁻¹⁶ | 75.0% | 25.0% |
| one clock off by 3 × 10⁻¹⁶ | 0 | 100% |
| uncertainties understated threefold | 2.6% | 97.4% |

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0013/rehearsal
python3 make_synthetic.py ../inputs/calibration.json /tmp
python3 ../score.py ../inputs/calibration.json /tmp/synthetic-consistent.json /tmp/score.json
```
