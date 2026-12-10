# PROBE-0017 rehearsal. Synthetic, no held-out value used as a reading

Every held-out reading here is invented by [make_synthetic.py](make_synthetic.py). The calibration and the sensitivities are the real ones in [../inputs/calibration.json](../inputs/calibration.json).

**Uncertainty sizes.** Four are published sizes Agent B had already seen or remembered before the freeze: 2.5 × 10⁻⁷ (NIST hydrogen–caesium), 4.9 × 10⁻⁷ (USNO rubidium–hydrogen), 4.8 × 10⁻⁶ (SYRTE caesium–hydrogen), 3.5 × 10⁻⁶ (NIST mercury ion–caesium). Four are guesses: 2 × 10⁻⁵, 1 × 10⁻⁶, 1 × 10⁻⁶ and 1 × 10⁻⁷ for the two strontium pairs, ytterbium and the ytterbium-ion pair. The power figures below move with those guesses.

| World | Verdict of the frozen scorer | Largest z | Beyond the limit |
|---|---|---:|---|
| [every pair reads zero](synthetic-universal.json) | [PASS](synthetic-universal-score.json) | 1.67 | none |
| [anomaly follows the fine-structure sensitivity, at the edge the calibration allows](synthetic-alpha-edge.json) | [FAIL-TRANSFER](synthetic-alpha-edge-score.json) | 273 | five pairs |
| [anomaly on hyperfine transitions only, 5 × 10⁻⁶, invisible to the calibration](synthetic-hyperfine-only.json) | [FAIL-TRANSFER](synthetic-hyperfine-only-score.json) | 6.7 | the ytterbium and PTB strontium pairs |

In the first world the scorer also reports the rivals: the held-out pairs fix the fine-structure coupling 148 times more narrowly than the calibration and the quark-mass coupling 22 times more narrowly, and both edges of each calibration interval lie more than 40 held-out uncertainties away.

## Coverage

20,000 sets per point; family-wise 99% limit for eight, 3.227. [Results](coverage-study.json)

| Rival | Coupling k | FAIL-TRANSFER |
|---|---:|---:|
| none | 0 | 1.0% |
| fine-structure sensitivity | 2 × 10⁻⁸ | 4.3% |
| | 4 × 10⁻⁸ | 33.7% |
| | 6 × 10⁻⁸ | 82.6% |
| | 1 × 10⁻⁷ | 100% |
| | 3.9 × 10⁻⁶, the calibration's edge | 100% |
| quark-mass sensitivity | 3 × 10⁻⁶ | 3.3% |
| | 6 × 10⁻⁶ | 23.1% |
| | 1 × 10⁻⁵ | 81.4% |
| | 2 × 10⁻⁵ | 100% |
| hyperfine only | 1 × 10⁻⁶ | 3.3% |
| | 2 × 10⁻⁶ | 21.9% |
| | 4 × 10⁻⁶ | 95.4% |

**The rule is silent** below about 4 × 10⁻⁸ in the fine-structure coupling, 6 × 10⁻⁶ in the quark-mass coupling and 2 × 10⁻⁶ in a hyperfine-only anomaly, if the guessed sizes are right.

## Replay

```sh
python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```
