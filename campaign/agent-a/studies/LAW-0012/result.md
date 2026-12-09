# LAW-0012 · Equal terminal rotor records concealed a ten-percentage-point difference in decay survival

The held event-label simulation returned **0.317304** surviving cells on route A and **0.218950** on route B. By construction, these route mixtures have the same full nominal four-position rotor distribution and mean 15.14998036 stage exchanges. A rule calibrated on three independent local races forecast survival 0.318923 and 0.219918, respectively. A rule that carried only the first clock's final distribution and mean exchange ledger missed the second route. An exact rational construction gives a nominal survival gap of 0.099061, so any common forecast must miss at least one route by about 0.04953.

| Intervention | Calibrated survival | Simulated survival | Rotor in position 0, forecast / simulation | Mean issued transport quanta, simulation |
|---|---:|---:|---:|---:|
| Three-stage control | .729519 | .728425 | .277225 / .276300 | 3.000000 |
| Route A | .318923 | .317304 | .251626 / .253029 | 15.131075 |
| Route B | .219918 | .218950 | .251627 / .249588 | 15.149513 |
| Decay disconnected on B | 1 | 1 | .251627 / .251346 | 15.148975 |
| Slow rotor on A | .318923 | .318254 | .491792 / .492258 | 15.108400 |
| Slow rotor on B | .219918 | .218583 | .414470 / .414188 | 15.135975 |
| Triple all event weights on A | .318923 | .318300 | .251626 / .250083 | 15.129700 |

Slowing the rotor by a factor of 16 separated the routes in a second first-clock setting while each decay result stayed within its original forecast tolerance. The rival survived the positive control, original A, disconnected decay, slow A and common rescaling. It missed survival and joint cells on original B and slow B. The full route-dependent law passed all five registered checks in all seven cases. The maximum measured joint-cell residual was .001780 per issue. Independent nominal kernel evaluation agreed with the geometric-sum forecast to 4.72×10⁻¹⁶. Every combination of setting and route had 240,000 issued clock pairs, with zero missed reunions, totaling 1,680,000 issued pairs. Three independent calibration cohorts contributed 12,000,000 commissioning issues.

This establishes conditional population-level clock transfer using the entire physical route distribution and dimensionless competition ratios. The rates and memoryless event-selection rule were supplied. The simulated registers never received elapsed time, but a continuous-time exponential-race implementation has the same endpoint statistics. A common rescaling leaves both clock readings and the work-mark ledger invariant, so these observations cannot recover an absolute interval. The reference drive was maintained externally and the conversion from stage counts to a dimensional energy is unspecified. No spatial ruler entered this study.

[Protocol and controls](protocol.md) · [Exact matched pair](routes.json) · [Calibration](calibration.json) · [Frozen joint predictions and calibration covariance](forecasts.json) · [Raw issue ledgers](raw.json) · [All candidate and rival scores](scores.json) · [Figure](figure.svg) · [Clean replay](replay.log)
