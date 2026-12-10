# PROBE-0018 rehearsal. Synthetic, no held-out value used as a reading

Every held-out reading here is invented by [make_synthetic.py](make_synthetic.py). The candidate band, the rival values and the M87* predictors are the real ones in [../inputs/calibration.json](../inputs/calibration.json).

**Uncertainty sizes.** 0.09, 0.10 and 0.17 are what Agent B remembers for the three readings; they were not checked. The two Sgr A* readings share one image, so their errors are drawn with correlation 0.9, a guess.

| World | Verdict of the frozen scorer | Largest z against the band | Rivals excluded |
|---|---|---:|---|
| [true δ in the middle of the candidate band](synthetic-point-mass.json) | [PASS](synthetic-point-mass-score.json) | 0.89 | the dark star only (4.1); exponential metric 1.5, extremal charge 2.2 |
| [true δ that of a Newtonian dark star](synthetic-dark-star.json) | [FAIL-TRANSFER](synthetic-dark-star-score.json) | 4.36 | the exponential metric (5.7) |

## Coverage

20,000 sets per point; family-wise 99% limit for three, 2.935. [Results](coverage-study.json)

| True δ for both objects | FAIL-TRANSFER | Exponential metric excluded | Extremal charge excluded | Dark star excluded |
|---|---:|---:|---:|---:|
| 0, no spin | 0.4% | 1.5% | 41.9% | 99.1% |
| −0.038, middle of the band | 0.3% | 3.8% | 26.2% | 97.3% |
| −0.076, fastest spin | 0.4% | 8.3% | 15.3% | 93.2% |
| +0.046, exponential metric | 1.5% | 0.8% | 62.2% | 99.8% |
| +0.15 | 13.3% | | | |
| +0.25 | 50.0% | | | |
| +0.35 | 87.4% | | | |
| −0.15 | 2.9% | | | |
| −0.230, extremal charge | 14.4% | 62.0% | 0.9% | 39.7% |
| −0.35 | 61.2% | | | |
| −0.456, dark star | 93.0% | 99.8% | 40.1% | 0.9% |

**The rule is coarse.** It is silent for a shadow up to about 25% larger or 30% smaller than the candidate's. It cannot tell the candidate from the exponential metric, and it separates an extremal charge about one time in four. It does catch a Newtonian dark star.

## Replay

```sh
python3 make_synthetic.py ../inputs/calibration.json /tmp/rehearsal
```
