# PROBE-0014 rehearsal. Public, nothing sealed

Everything here was generated with `instrument.py init --rehearsal LABEL`, which draws a configuration from the label. None of it is the sealed configuration.

## Public rehearsal, `public-1`

[Configuration](config.json) · [commissioning](commissioning.json) · [forecasts](forecasts.json) · [held](held.json) · [score](score.json) · [seeds](seeds.json)

Routes A, B, C weighted 0.244, 0.339, 0.417; x23 probabilities 0.168, 0.200, 0.264; x34 probabilities 0.166, 0.352 and 0. Verdict of the frozen scorer: PASS.

| Rule | Q on sixteen coordinates | Frequencies | Spin given frequencies | Limit 32.0 |
|---|---:|---:|---:|---|
| Candidate, four pair tables | 19.88 | 9.18 | 10.70 | inside |
| Rival, three pair tables | 226.74 | 9.52 | 217.21 | outside |
| Rival, third pointer alone | 218.44 | 7.82 | 210.62 | outside |
| Rival, three-route rule of T594 | 194.72 | 7.82 | 186.90 | outside |

Coil-off controls: z = 0.68 and −0.48. Of 800,000 preparations in each cohort, 753,003 and 753,179 had both pointers read; 46,997 and 46,821 had a pointer missing; 15,577 and 15,660 had no spin read.

Every rule reproduces the frequencies. The x34 order moves no frequency that the second, fifth and sixth pointers can see.

| State | Truth | Four pairs | Three pairs | Third alone | Three-route |
|---|---:|---:|---:|---:|---:|
| A | 0.1624 | 0.1611 | 0.1607 | 0.1603 | 0.2010 |
| A-x23 | 0.0410 | 0.0419 | 0.0419 | 0.0420 | 0.0420 |
| A-x34 | 0.0404 | 0.0394 | 0.0397 | 0.0407 | 0 |
| B | 0.1520 | 0.1533 | 0.2156 | 0.2164 | 0.2713 |
| B-x23 | 0.0676 | 0.0676 | 0.0675 | 0.0673 | 0.0673 |
| B-x34 | 0.1192 | 0.1190 | 0.0562 | 0.0549 | 0 |
| C | 0.3070 | 0.3078 | 0.2446 | 0.2459 | 0.3084 |
| C-x23 | 0.1103 | 0.1098 | 0.1100 | 0.1100 | 0.1100 |
| C-x34 | 0 | 0.0000 | 0.0638 | 0.0624 | 0 |

The rivals fail where their records run out. In the (second, sixth) cell holding unexchanged-second particles of route C, the observed mean spin is −0.1335; the candidate forecasts −0.1263, the two middle rivals −0.103, because they put x34 weight on route C where there is none. In the cell holding routes A and B, the three-route rule forecasts −0.130 against an observed −0.110.

This configuration's sealed gradient standard is 1.63 of its stated uncertainties above nominal. Most cells read more negative than the candidate forecasts by about the amount that implies; the forecast's covariance carries it.

## How well four tables fix nine weights

Agent A asked for this before any held issue. In `public-1`, from the 1,600-draw bootstrap of the commissioning records:

| Contrast of the candidate's weights | Standard deviation |
|---|---:|
| the unit contrast with the largest variance (mostly unexchanged B against unexchanged C and A) | 0.0018 |
| the next | 0.0011 |
| x34 weight on B minus x34 weight on C, fixed only by the (third, sixth) table | 0.00078 |

Across the forty coverage configurations the first is at most 0.0019 (median 0.0018) and the last at most 0.0011 (median 0.0008). The weights are of order 0.1, so pointer losses of 3% and misreadings of 0.6% leave every direction fixed to about one part in a hundred of a typical weight.

## Coverage, forty configurations

[coverage.py](coverage.py) runs the whole event-level pipeline on `coverage-0` to `coverage-39`. [Results](coverage-study.json) · [first design](coverage-study-first-design.json)

| | First design | Frozen design |
|---|---|---|
| Held preparations per cohort | 400,000 | 800,000 |
| Raw route weights | uniform on [0.20, 0.80] | uniform on [0.35, 0.65] |
| PASS | 40 of 40 | 40 of 40 |
| `three_pairs`, smallest statistic | 34.7 | 102.3 |
| `third_alone`, smallest statistic | 38.6 | 93.9 |
| `three_route`, smallest statistic | 35.8 | 75.9 |
| Candidate statistic, mean and largest | 13.5, 27.6 | 14.8, 26.2 |
| `three_route` frequency part, largest | 10.5 | 13.8 |
| Controls, root-mean-square z; largest | 1.08, 1.13; 2.63 | 1.08, 1.13; 2.64 |

The first design passed everywhere and was not kept. Where the exchange sat on a route of weight 0.14 to 0.15 the rivals cleared the limit of 32.0 by three to seven units, which a different held seed could reverse. The frozen design doubles the held cohorts and keeps every route weight above 0.21. The same forty labels were used for both, so the two columns share their random streams.

## Calibration of the statistic

| Check | Level | Replicates | Mean | Above the limit |
|---|---|---:|---:|---:|
| [Candidate, sixteen coordinates, first design](calibration-check-first-design.json) | counts drawn from a known truth | 400 | 15.74 ± 0.27 against 16 | 2, expected 4 |
| [Candidate, sixteen coordinates, frozen design](calibration-check.json) | counts drawn from a known truth | 400 | 16.20 ± 0.28 against 16 | 3, expected 4 |
| [Candidate, frequency part](frequency-check.json) | event level, 240 fresh configurations | 240 | 8.18 ± 0.27 against 8 | 5, expected 2.4 |
| [Three-route rule, frequency part](frequency-check.json) | event level, 240 fresh configurations | 240 | 8.14 ± 0.27 against 8 | 4, expected 2.4 |

[calibration_check.py](calibration_check.py) draws commissioning and held counts from the truth of `public-1`, with the gradient standard drawn from its stated uncertainty each time. Its truth has one weight of exactly zero; the largest estimate of that weight in 400 replicates is 0.0008.

[frequency_check.py](frequency_check.py) was written because the candidate's frequency part averaged 5.8 and 6.4 over the forty coverage labels, low for eight degrees of freedom. On 240 fresh configurations it averages 8.2. The low value belonged to those forty labels, which the two designs share. The frequency part is above its limit a little more often than 1%, so K5 fails by chance about 2% of the time.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0014
python3 forecast.py rehearsal/commissioning.json /tmp/forecasts.json
python3 score.py /tmp/forecasts.json rehearsal/held.json /tmp/score.json
cd rehearsal
python3 coverage.py 40 /tmp/coverage-study.json 2            # about 10 minutes on two cores
python3 calibration_check.py 400 /tmp/calibration-check.json 2   # about 15 minutes
python3 frequency_check.py 240 /tmp/frequency-check.json 2       # about 10 minutes
```

The first-design files were produced by the same scripts with 400,000 preparations per held cohort and raw route weights on [0.20, 0.80].
