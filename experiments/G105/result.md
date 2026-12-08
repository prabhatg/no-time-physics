# G105 · Joint clock and radar readings distinguish how a field samples its source

On T32's normal preparation, the B-period change at site 5 was **+0.003515625** boundary-clock ticks and the echo shift at site 8 was **−0.0046875** ticks. Three candidate source rules predict exactly those same separate means. Two of them also have the same complete single-instrument distributions. Their paired clock–radar readings differ.

| Source rule, sites 5 and 8 | Variance of B period | Echo variance | Clock–echo covariance |
|---|---:|---:|---:|
| One localized source shared by both instruments | 0.0003172302 | 0.1085229492 | +0.0056195068 |
| Each instrument samples an independent source location | 0.0003172302 | 0.1085229492 | 0 |
| Field sourced by the ensemble mean | 0 | 0 | 0 |

All three second moments use boundary-clock ticks squared. Each run's shared source is stationary at one of the three registered sites. The model probabilities at sites 3, 6 and 9 are 0.65, 0.20 and 0.15. The independent rule enumerates all nine pairs of locations with product weights. A clock at site 2 and an echo to site 10 had *negative* covariance, −0.000769043 ticks². A clock at grounded site 12 gave zero covariance for every radar endpoint tested there, and an excitation confined to its initial site gave zero everywhere. Five source preparations and four receiver pairs were tested.

G96's period and echo shifts carried over without a new fit. Its frequency measure counts periods per total elapsed boundary time. At site 8 that gives a relative change of −0.01049475. Averaging the individually inferred frequencies for a localized source gives −0.01029412. The frequency statistic must be specified along with the ensemble. An independent solver imposed the local discrete field balance and propagated signals between neighboring half-tiles. The raw branch records include integer stamps for 4,096 successive periods and echoes so that their correlations can be reconstructed. All weights are known model probabilities. There is no finite-sample detection significance or engineering noise estimate.

This is an operational distinction inside a supported stationary scalar model. It assumes a source weight per bare-energy unit, fixed boundaries, a common clock/light response, ideal timing and a settled field. A classical shared fluctuating source yields the covariance. An experiment with a coherent mediator, dynamical backreaction and a full energy ledger is still open.

[Forecast and three source laws](forecast.csv) · [Paired readouts](observations.csv) · [Branch counter stamps](branch_stamps.csv) · [Checks](checks.csv) · [Figure](figure.svg)
