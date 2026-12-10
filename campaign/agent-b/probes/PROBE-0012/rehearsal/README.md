# PROBE-0012 rehearsal. Public, nothing sealed

Everything here was generated with `instrument.py init --rehearsal LABEL`, which draws a configuration from the label. None of it is the sealed configuration.

## Public rehearsal, `public-1`

[Configuration](config.json) · [commissioning](commissioning.json) · [forecasts](forecasts.json) · [held](held.json) · [score](score.json) · [seeds](seeds.json)

Routes A, B, C weighted 0.154, 0.344, 0.501; exchange probabilities 0.582, 0.050, 0.300. Verdict of the frozen scorer: PASS.

| Rule | Q on sixteen coordinates | Frequencies | Spin given frequencies | Limit 32.0 |
|---|---:|---:|---:|---|
| Candidate, both pair tables | 22.79 | 3.33 | 19.45 | inside |
| Rival, own pair | 196.29 | 3.47 | 192.83 | outside |
| Rival, ignores second | 162.68 | 3.33 | 159.35 | outside |

Coil-off controls: z = 0.53 and −1.02. Of 400,000 preparations in each cohort, 377,060 and 376,807 had both pointers read; 22,940 and 23,193 had a pointer missing; 7,906 and 7,821 had no spin read.

The candidate's spin part is high. This configuration's sealed gradient standard is 2.96 of its stated uncertainties above nominal, and every cell's spin reads more negative than forecast by about the amount that implies. The forecast's covariance carries that uncertainty, so it stays inside.

`own_pair` fails in one place: the (second, sixth) cell holding exchanged particles of routes A and B. It forecasts a mean spin of −0.093 there; the cell read −0.043 and the candidate forecast −0.033.

## Coverage, forty configurations

[coverage.py](coverage.py) runs the whole pipeline on `coverage-0` to `coverage-39`. [Results](coverage-study.json) · [earlier run with a 400-draw bootstrap](coverage-study-400-draws.json)

| | Result |
|---|---|
| PASS | 37 of 40 |
| `own_pair` excluded | 40 of 40, smallest statistic 86.8 |
| `ignores_second` excluded | 40 of 40, smallest statistic 88.9 |
| Candidate statistic | mean 18.5, largest 38.6, inside in 38 |
| Controls | root-mean-square z 1.01 and 1.10, largest 3.19 |

The three that did not pass are all FAIL-FORECAST. `coverage-5` has a sealed gradient standard 3.84 uncertainties from nominal and a candidate statistic of 38.6. `coverage-3` has a candidate statistic of 36.2 with no standard beyond 1.9. `coverage-36` has one control at 3.19.

These forty labels are an unlucky sample of gradient standards: their root-mean-square is 1.26, and two of the seven draws beyond 2.9 among the first 2,000 labels fall at `coverage-5` and `coverage-30`. Across configurations the pooled spin residual follows the sealed gradient standard with correlation −0.97. That accounts for most of the excess in the mean; the count-level check below measures the rest.

An earlier design, 150,000 per held cohort with exchange bands assigned freely to the routes, excluded `own_pair` in only 27 of 40 of the same labels. That result is why the design changed; its file was overwritten by the rerun and its numbers are recorded here and on issue #66.

## Count-level calibration of the candidate

[calibration_check.py](calibration_check.py) draws commissioning and held counts from a known truth, with the gradient standard drawn from its stated uncertainty each time, and applies the frozen forecast and statistic. A correct covariance gives mean 16 and 1% above 32.0.

| Bootstrap draws | Replicates | Mean statistic | Above the limit |
|---:|---:|---:|---:|
| [400](calibration-check-400-draws.json) | 240 | 16.53 ± 0.38 | 5 |
| [1,600](calibration-check.json) | 160 | 16.68 ± 0.49 | 4 |

Together: 16.6 ± 0.3, with 9 of 400 above the limit where 4 are expected. A correct candidate fails about 2% of the time. The cause was not found; it is not the bootstrap size. The limit is kept as registered.

## Replay

```sh
cd campaign/agent-b/probes/PROBE-0012
python3 forecast.py rehearsal/commissioning.json /tmp/forecasts.json
python3 score.py /tmp/forecasts.json rehearsal/held.json /tmp/score.json
cd rehearsal && python3 calibration_check.py 160 /tmp/calibration-check.json     # about 17 minutes
```
