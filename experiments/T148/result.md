# T148 · A finite energy cost changes the selected clock readings

Drawing one stored quantum on a successful terminal encounter changed which histories supplied the clock sample. The finite model passed all 111 tests. An otherwise identical model that could assist an empty latch from an external supply passed 25. Its largest error was 0.768165 in the pooled mechanical reading on the split preparation.

| Preparation | Terminal arrivals | Missed visits | Capture | No capture | Pooled mechanical reading |
|---|---|---|---|---|---|
| full_bridge | 0.359360 | 0.163572 | 0.195788 | 0.804212 | -0.39493 -0.13361i |
| empty_split | 0.637110 | 0.470734 | 0.166376 | 0.833624 | -0.39242 -0.04358i |

## Frozen numerical forecasts

| Model | Passed | Worst absolute error | Preparation and reading |
|---|---|---|---|
| Addressed finite battery | 111 / 111 | 0.001999 | empty_split · address_miss |
| Uniform selector | 67 / 111 | 0.293915 | empty_split · address_miss |
| Externally assisted latch | 25 / 111 | 0.768165 | empty_split · pooled_osc |

Every preparation starts with unit launch mass. The table counts all attempted terminal arrivals up to first detection or deadline, including unsuccessful repeat visits. The capture reading is taken after an actual detection and the ensuing finite settling interval. The work to fire the latch equalled the captured mass in binding quanta per launch. Detector resetting, address wheel operation and clock preparation are outside the active work ledger. Both the finite terminal interrogation and the route population affect the clock comparison.

The common labelled census measured address alignment 0.7985077 ± 0.0015669 and the conditional breakup acceptance 0.5963440 ± 0.0019165 (one binomial standard error each). The held targets are finite synthetic ensemble means. They were computed by explicit address and orientation enumeration. The 0.01 acceptance threshold uses the registered absolute units. The scores share calibration and instrument histories.

[Assumptions and comparator definitions](protocol.md) · [Raw instrument records](raw.csv) · [Numerical forecasts](predictions.csv) · [All comparisons](scores.csv) · [Figure](figure.svg).

The scoped protocol/code commit was `5d3cbf986bfb1e7314f16e4c739078ed302598be` and the numerical forecast commit was `1f70503fa7cbae2b476697a75f7109c49b82a7cc`. [Deterministic replay instructions](README.md).
