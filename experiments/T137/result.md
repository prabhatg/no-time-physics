# T137 · Clock agreement at a mechanical zero crossing

The same local breakup calibration transferred to an acoustic period, a local spin gap and a spin reading taken when the acoustic clock reached its first zero. The fixed-bath model missed five of nine comparisons. Its largest error was 0.225248 in the lean preparation’s spin fringe.

| Preparation | Acoustic ω | Exchange gap | Spin fringe at first zero |
|---|---|---|---|
| caged | 0.137815 | 0.736086 | -0.372773 +0.267657i |
| lean | 0.130403 | 0.711891 | -0.353846 +0.229973i |
| charged | 0.118466 | 0.742583 | -0.478392 -0.410393i |

## Frozen forecast comparisons

| Forecast | Within 0.01 | Largest error | Preparation | Reading |
|---|---|---|---|---|
| finite | 9/9 | 0.001093 | caged / standard | spin_at_first_zero |
| fixed reservoir | 4/9 | 0.225248 | lean / standard | spin_at_first_zero |

A bead-mass and bond-compliance calculation predicted the fundamental frequency. The held device integrated all bead coordinates and both spin amplitudes until an end bead crossed its equilibrium position. The spin mean is a complex ensemble fringe. Its modulus need not be one. Both clocks used a supplied time coordinate during this active readout. Recovering this comparison from a material event schedule alone remains open.

The training census accepted 16,425 of 32,768 inverse-oriented exchanges, giving q = 0.50125122 with binomial standard error 0.002762. All predictions use this same calibration. The held target enumerates the finite synthetic apparatus exactly, apart from solver and rounding error. The 0.01 limit is a fixed absolute tolerance in the registered units. Rows from one preparation share calibration and material parameters, so pass counts are descriptive.

[Registered protocol and assumed laws](protocol.md) · [Unrounded-by-report instrument records](raw.csv) · [Frozen numerical predictions](predictions.csv) · [All comparisons](scores.csv) · [Model totals](summary.csv) · [Figure](figure.svg).

The scoped protocol and code freeze was `e10ed4139d250adffe1eb5f317028c862b1faf89`. The subsequent numerical forecast commit was `3a7210319b1ca3448ef4dc87e872e5ed0dd05e85`. [Replay instructions and table definitions](README.md).
