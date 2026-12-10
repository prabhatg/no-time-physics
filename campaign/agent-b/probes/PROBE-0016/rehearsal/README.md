# PROBE-0016 rehearsal. Synthetic, no held-out value

Every held-out reading here is invented by [make_synthetic.py](make_synthetic.py). The uncertainty sizes, 1.9, 2.4, 4 and 5 parts per million, are round numbers consistent with where the four rows sit in a table ordered by uncertainty; none is transcribed. The calibration and the acoustic controls are the real ones in [../inputs/calibration.json](../inputs/calibration.json).

| World | Verdict of the frozen scorer | Largest z | Beyond the limit | Noise-class mean (ppm) |
|---|---|---:|---|---:|
| [every thermometer reads the acoustic value](synthetic-one-k.json) | [PASS](synthetic-one-k-score.json) | 1.28 | none | +0.7 |
| [the three noise thermometers read 10 ppm high](synthetic-noise-high.json) | [FAIL-TRANSFER](synthetic-noise-high-score.json) | 6.03 | NIM/NIST-17, NIM/NIST-15 | +13.4 |

## Coverage

20,000 sets per offset. [Results](coverage-study.json)

| Offset common to the four held-out thermometers | FAIL-TRANSFER |
|---:|---:|
| 0 | 0.7% |
| 3 ppm | 10.2% |
| 5 ppm | 43.6% |
| 8 ppm | 95.2% |
| 10 ppm | 99.9% |
| 15 ppm | 100% |

## Acoustic controls, real values read before the freeze

Each of the nine other acoustic determinations against LNE-17, with the published correlation coefficient: none beyond 1.23 standard uncertainties; family-wise limit for nine, 3.261. They are in every score file under `acoustic_controls_read_before_the_freeze`.

## Replay

```sh
python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```
