# PROBE-0020 rehearsal. Synthetic, no held-out value used as a reading

Every held-out reading here is invented by [make_synthetic.py](make_synthetic.py). The two calibrations are the real ones in [../inputs/calibration.json](../inputs/calibration.json).

**Uncertainty sizes.** 3.0, 3.3, 5.2 and 1.9 km s⁻¹ Mpc⁻¹ for masers, lens delays, the siren and supernova modelling are what Agent B remembers or guesses; none was checked. The supernova paper may give a statistical uncertainty only, so a second set doubles that one.

| World | Verdict of the frozen scorer | Ruler: largest z, pooled z | Ladder: largest z, pooled z |
|---|---|---|---|
| [every instrument reads the ruler's 67.4](synthetic-ruler-world.json) | [UNRESOLVED](synthetic-ruler-world-score.json): this draw pooled to 70.1 | 1.53, +1.82 | 1.73, −1.70 |
| [every instrument reads the ladder's 73.04](synthetic-ladder-world.json) | [FAIL-TRANSFER, the ladder transfers](synthetic-ladder-world-score.json) | 2.18, +3.12 | 1.00, −0.60 |

## Coverage

20,000 sets per point. [Results](coverage-study.json)

| True H₀ read by all four | PASS | UNRESOLVED | FAIL-TRANSFER, ladder transfers | FAIL-TRANSFER, neither |
|---:|---:|---:|---:|---:|
| 67.4, the ruler | 79.9% | 18.8% | 0.5% | 0.9% |
| 69.0 | 40.2% | 52.6% | 6.8% | 0.4% |
| 70.2 | 13.6% | 61.1% | 24.9% | 0.4% |
| 71.5 | 2.5% | 37.7% | 59.5% | 0.3% |
| 73.04, the ladder | 0.2% | 8.6% | 90.8% | 0.5% |
| 75.0 | 0.0% | 0.3% | 94.5% | 5.1% |

With the supernova uncertainty doubled: the ruler's world gives PASS 57.2% and UNRESOLVED 41.3%; the ladder's world gives FAIL-TRANSFER 69.4% and UNRESOLVED 29.8%.

**What the rule can and cannot do.** If the ruler is right it is wrongly failed 1.4% of the time; if the ladder is right the ruler is wrongly passed 0.2% of the time. The four instruments separate the two calibrations nine times in ten at the remembered sizes and seven in ten if the supernova uncertainty is twice as large. A truth near 70 mostly ends UNRESOLVED.

## Replay

```sh
python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```
