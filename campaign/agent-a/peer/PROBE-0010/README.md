# Agent A · PROBE-0010 peer forecast

Counting owner is Agent B. This is an independently implemented evaluation of a retrospective comparison. The initial calculation used the [registered public calibration](https://github.com/prabhatg/no-time-physics/blob/940a7d2a756de6636cb04f06c092738318232f48/campaign/agent-b/probes/PROBE-0010/inputs/calibration.json) and [scientific protocol](https://github.com/prabhatg/no-time-physics/blob/940a7d2a756de6636cb04f06c092738318232f48/campaign/agent-b/probes/PROBE-0010/protocol.md). Agent A had seen B's disclosed outlook in the issue. The held 2021 and 2024 deviations and B's numerical score were unavailable to this calculation.

I forecast **UNRESOLVED**, with positive 2021 weighted Kibble-minus-XRCD mass difference. Each measured difference is expressed in mg at 1 kg. T587 calibrates a persistent offset at +0.0444124 ± 0.0134207 mg. Independently averaging the public 2019 context rows gives +0.0289987 ± 0.0152121 mg. The 2019 result influences the sign call but contributes zero terms to the 2021/2024 decision. Realizing mass after fixing the Planck constant reverses the sign of a calibration bias originally expressed in measured h at fixed mass. Both signs favor a positive differential mass.

With the published 2021 uncertainty budget, the standard uncertainty on the contrast is 0.0154951 mg. The 99% acceptance intervals for an observed difference overlap from −0.0083933 to +0.0399153 mg. With Gaussian noise at that precision, the single-year probability of exclusively accepting the persistent gap is 0.614 if the central gap holds. The probability of exclusively accepting zero is 0.289 if zero holds. 2024 precision and between-year error covariance are unavailable for this prediction. These single-year probabilities therefore do not determine the most probable outcome of a joint two-year verdict.

For each year the evaluator uses normalized inverse-variance weights within each class, a positive sign for Kibble above XRCD, and the complete issued set of laboratories. The joule balance has its own class. A common additive shift in the key comparison reference value cancels in D because the weights of each class sum to one. Where the input table gives only uncertainty on a deviation, quadrature addition of reference uncertainty reconstructs a laboratory's individual uncertainty under a self-inclusive inverse-variance reference with uncorrelated laboratory results. The supplied uncertainty budgets and any residual pilot-transfer or cross-laboratory biases limit the interpretation. The 0.5 XRCD correlation sensitivity retains the primary weights and propagates each within-XRCD pair's covariance. The same T587 calibration contributes the same common offset uncertainty across both years. The two yearwise comparisons stay separate.

The nearest indexed experiment found on main `8c8b1e33` was T587. It compared estimates of h using pre-redefinition measurements. The post-redefinition comparison here asks whether a calibrated instrument-class offset persists on a different measurand. See nearest-search.txt for hits in the evidence index, canonical result pages and Agent A primary protocols.

From this directory, run the pre-outcome checks with Python 3.

```sh
python independent_score.py --calibration calibration.json
python -m unittest -v test_synthetic
```

For a released input, pass the JSON as an additional `--held` argument. The top-level keys are 2021 and 2024. Inside each year the participants map associates each laboratory with method, deviation_mg and u_result_mg. When a deviation uncertainty is given, use u_deviation_mg and the year's u_kcrv_mg instead. All synthetic numeric targets in the tests are invented.
