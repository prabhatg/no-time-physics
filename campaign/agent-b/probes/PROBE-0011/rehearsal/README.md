# PROBE-0011 rehearsal. Synthetic, no published value

Every reading here is invented by [make_synthetic.py](make_synthetic.py) with round uncertainty sizes: five readings at 730 km in one shared group (one coarse at 5 ns statistical and 9 ns systematic, four fine at 1 and 3 ns) and one elsewhere at 1.1 × 10⁻⁶. Half of each grouped reading's systematic variance is common. The calibration is the real one in [../inputs/calibration.json](../inputs/calibration.json).

| World | True ε | Verdict of the frozen scorer | Candidate pooled z | Rival pooled z |
|---|---:|---|---:|---:|
| [one speed](synthetic-one-speed.json) | 0 | [PASS](synthetic-one-speed-score.json) | 1.48 | −5.19 |
| [the 2011 offset](synthetic-offset-2011.json) | 2.4 × 10⁻⁵ | [FAIL-TRANSFER](synthetic-offset-2011-score.json) | 24.26 | 0.06 |
| [a small offset](synthetic-offset-3e-6.json) | 3 × 10⁻⁶ | [PASS](synthetic-offset-3e-6-score.json) | 1.83 | −5.11 |

The third world passes with a true offset in it. That is the resolution of the design, stated before scoring.

## Coverage

[coverage.py](coverage.py) draws 5,000 sets for each of four true offsets and three degrees of sharing (ρ = 0, 0.5, 1) and applies the frozen scorer. [Results](coverage-study.json)

| True ε | PASS, ρ = 0 / 0.5 / 1 | FAIL-TRANSFER | UNRESOLVED |
|---:|---|---|---|
| 0 | 99.0% / 99.0% / 99.1% | 0 / 0.06% / 0.64% | 1.0% / 1.0% / 0.3% |
| 3 × 10⁻⁶ | 15% / 23% / 27% | 76% / 68% / 65% | 9% / 8% / 8% |
| 6 × 10⁻⁶ | 0 | 100% / 100% / 99.96% | 0 / 0 / 0.04% |
| 2.4 × 10⁻⁵ | 0 | 100% | 0 |

With independent systematics in the standard deviation, a true candidate would have been flagged in 1.1%, 8.1% and 15.8% of sets at ρ = 0, 0.5 and 1. That is why decisions use the fully shared value.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0011/rehearsal
python3 make_synthetic.py /tmp
python3 ../score.py ../inputs/calibration.json /tmp/synthetic-one-speed.json /tmp/score.json
python3 coverage.py ../inputs/calibration.json /tmp/coverage-study.json
```
