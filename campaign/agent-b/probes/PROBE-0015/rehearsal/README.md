# PROBE-0015 rehearsal. Synthetic, no measured value

Every reading here is invented by [make_synthetic.py](make_synthetic.py) for the seven registered sources. The uncertainty sizes are round numbers of the scale Agent B remembers, 0.0095, 0.013, 0.010, 0.004, 0.005, 0.014 and 0.033 fm; none is transcribed from a paper. The two calibrations are the real ones in [../inputs/calibration.json](../inputs/calibration.json).

| World | Verdict of the frozen scorer | Largest z against the candidate | Sources beyond the limit | Largest z against the rival | Pooled mean (fm) | Birge ratio |
|---|---|---:|---|---:|---:|---:|
| [every source reads the candidate](synthetic-one-length.json) | [PASS](synthetic-one-length-score.json) | 1.33 | none | 6.06 | 0.8380 | 0.80 |
| [every source reads the rival's value](synthetic-older-value.json) | [FAIL-TRANSFER](synthetic-older-value-score.json) | 8.64 | three | 1.27 | 0.8768 | 0.75 |
| [one precise source four uncertainties high](synthetic-one-high.json) | [FAIL-TRANSFER](synthetic-one-high-score.json) | 4.27 | Brandt-2022 | 6.76 | 0.8446 | 1.97 |

## Coverage

20,000 sets per world. [Results](coverage-study.json)

| World | PASS | FAIL-TRANSFER |
|---|---:|---:|
| every source reads the candidate | 99.1% | 0.9% |
| every source reads the rival's value | 0 | 100% |
| one precise source four uncertainties high | 20.6% | 79.4% |
| true scatter twice the quoted uncertainties | 44.0% | 56.0% |

UNRESOLVED did not occur: with sources this precise the rival is always excluded when the candidate holds.

## Replay

```sh
python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```
