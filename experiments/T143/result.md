# T143 · Does a local arbitration or detector change which clock histories return?

Local arbitration matters independently of the two single-channel calibrations. Replacing fair arbitration with momentum-aligned arbitration only when both proposals expire together failed 60 of 68 eligible comparisons on the fair fixture. Its worst eligible complex error was **0.303647** and its worst pooled error was **0.375422**. Reversing the cross-forecast failed 60 of 68 as well. On their own physically matched devices both rules passed all eligible comparisons.

| Arbitration | Route | Carrier minus courier home mass | Carrier/courier A gap | Carrier/courier B gap |
|---|---|---:|---:|---:|
| Fair | Opal | +0.032080 | 0.060525 | 0.241440 |
| Fair | Indigo | +0.045672 | 0.034703 | 0.147273 |
| Momentum priority | Opal | +0.013935 | 0.051363 | 0.153322 |
| Momentum priority | Indigo | +0.026044 | 0.073946 | 0.266765 |

Within each row, the actual-home and independent-courier detectors have exactly the same probability of firing on each of the seven receipt ordinals to archived precision. They capture different clock ensembles because one detector’s arming shares the primary carrier’s history. Cross-arbitration and cross-detector effects are separate interventions. Local proposal waiting itself assumes a common three-attempt arbiter with discrete ties. No claim of scheduler independence follows.

## Calibration and limits

Each stochastic short rate used 262144 local Bernoulli counts. The estimates and one-standard-error binomial uncertainties are left 0.46044 ± 0.00097, right 0.55059 ± 0.00097, step0 0.69824 ± 0.00090, step1 0.63849 ± 0.00094, eff 0.79068 ± 0.00079. These calibration errors are shared across routes. Ideal one-contact phase, rod, voltage and calorimeter readings are exact inputs. The held evaluator sums finite ensembles with no sampling noise. Its limiting parameters are the supplied seven-receipt horizon, local bounded proposal law and material/circuit assumptions. No duration in seconds or inertia, electromagnetic constant or energy scale was derived. The independent courier’s motion and the clock-driving supports are outside the detector's work bill.

[Protocol and physical inputs](protocol.md) · [Registered errors](scores.csv) · [Figure](figure.svg)
