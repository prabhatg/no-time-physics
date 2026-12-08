# T138 · Two impulse clocks at first arrival

Accounting for finite energy transfers predicted every eligible first-arrival clock reading in the three preparations. Their missed-arrival probabilities range from 0.418077 to 0.692227. The regenerated reservoir produced a 0.282856 error in the lean rotor fringe at attempt 32.

| Preparation | Missed probability | Pooled rotor fringe | Pooled spin fringe | Pooled shared fringe |
|---|---|---|---|---|
| caged | 0.692227 | 0.54923 +0.71614i | 0.89763 +0.28851i | 0.79992 -0.57856i |
| lean | 0.500386 | 0.84089 +0.27049i | 0.84021 +0.27694i | 0.98305 +0.00457i |
| charged | 0.418077 | 0.76513 +0.38517i | 0.80472 +0.33845i | 0.97319 -0.06514i |

## Frozen forecast comparisons

| Forecast | Within 0.01 | Largest error | Preparation | Reading |
|---|---|---|---|---|
| finite | 397/397 | 0.000870 | charged / standard | timeout |
| fixed reservoir | 147/397 | 0.282856 | lean / standard | rotor_mass@32 |

Return mass is normalized per launch. The two clock fringes and the conjugate-rotor-weighted spin fringe are conditioned on capture. Late bins are retained, with the eligibility cutoff fixed at 0.000001 per launch. The clocks have no elapsed-time argument. Their impulse laws, a uniformly selected candidate contact on a supplied path and the capture rule are given. The local energy state changes which attempted contacts can succeed. A microscopic origin for the schedule and universal phase per impulse remains open. The detector is a passive remote marker with ideal absorption, and no detector reset or work cost was measured.

The training census accepted 16,425 of 32,768 inverse-oriented exchanges, giving q = 0.50125122 with binomial standard error 0.002762. All predictions use this same calibration. The held target enumerates the finite synthetic apparatus exactly, apart from solver and rounding error. The 0.01 limit is a fixed absolute tolerance in the registered units. Rows from one preparation share calibration and material parameters, so pass counts are descriptive.

[Registered protocol and assumed laws](protocol.md) · [Unrounded-by-report instrument records](raw.csv) · [Frozen numerical predictions](predictions.csv) · [All comparisons](scores.csv) · [Model totals](summary.csv) · [Figure](figure.svg).

The scoped protocol and code freeze was `b84516a082b7c1f3c6b187f15c445f8cd5b8148a`. The subsequent numerical forecast commit was `3458ba4d56ac369c03222cf3b2cdad603fb86b04`. [Replay instructions and table definitions](README.md).
