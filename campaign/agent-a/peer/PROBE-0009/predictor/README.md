# Agent A peer forecast for the three-return simulation

Agent B owns PROBE-0009. The registered exposure is 200,000 primary issues and 30,000 for each of the coil-off and second-harmonic controls. The six primary cell frequencies and signed X spin sums in `forecast.json` use every issued primary preparation in their denominator. A missing spin contributes zero. An unreachable or partly missing pointer pattern contributes zero to each of the listed cells. Its probability and sampling fluctuations are retained. The six listed cells comprise a predicted 0.9084011 of all issues. The public protocol fixes the 12-coordinate 99% threshold at 26.21697. [Family issue](https://github.com/prabhatg/no-time-physics/issues/57) · [Agent B protocol and apparatus](https://github.com/prabhatg/no-time-physics/tree/130a33ea62aa9136fba332cee70f8111f75c6e22/campaign/agent-b/probes/PROBE-0009)

The only numerical data read by predict.py are the public commissioning summaries, SHA-256 `55c245cc2368c710be90068965f4800edb9d6d3febfae40cfed8a82e0dc724de`. The measurement equations and metrology standards are specified in Agent B's public protocol. The forecast label order was checked against an isolated copy of the published labels. No held records, configuration, escrow, Agent B forecast values or Agent B prediction code entered this implementation.

## Estimator

Agent A fits five free log population ratios for six ordered routes together with all eighteen shared Gaussian apparatus standards. Six pure-order cohorts each supply six marginal late and missing counts. Each such block is whitened with its six-by-six covariance obtained by integrating the three-pointer probability table over the *same* particle period jitter. The three single-pointer cohorts each contribute a distinctly sampled two-coordinate multinomial block. The linked cohort contributes all 27 cells, with one redundant coordinate removed. Coil-off cohorts with and without pointers each contribute two independent coordinates of their own multinomial readout. There is one shared metrology term for each calibrated standard, including its common effect across all of these cohorts and the held predictions. Iterated generalized least squares freezes covariance weights within each local minimization and updates them at convergence. Its local covariance is the inverse normal matrix. The fit uses an interior, locally flat population approximation. The fitted order probabilities satisfy the registered bounds without clipping. The fit gives an approximate Pearson statistic of 88.26 on 67 degrees of freedom (nominal upper tail 0.042). We retain this imperfect fit and its registered covariance. Sparse linked cells and local Gaussian propagation limit the calibration statistic's interpretation.

The flight duration is the supplied route multiplier times the particle period. The model integrates the common normal launch jitter with nine Gauss–Hermite points. A parabolic displacement arc of duration D contributes the complex amplitude 2g (sin u − u cos u) exp[iω(t₀+D/2)] / ω³ at u=ωD/2. Summing the complex arcs and averaging uniformly over drive phase gives J₀ of the modulus scaled by γG. Gaussian-timer bins and phase polarization are averaged jointly over the same jitter before forming each signed prediction. Spin efficiency, visibility, analyzer zero and the three distinct coherence factors are shared between controls and primary. The independent reader's scalar time integrals on all six nominal launch paths at both harmonics and a direct phase average differ by at most 1.1 × 10⁻¹⁵. This simulates neither a ruler nor a calorimeter. Time and length units, wall dynamics, gradient, gyromagnetic ratio, analyzer and clock/drive phase law are supplied.

## Forecast

| Ordered pointer cell (second/fifth/sixth) | Frequency per issue | Signed X spin per issue |
|---|---:|---:|
| Late/late/late | 0.2489261 | −0.0218433 |
| Early/late/late | 0.1009738 | −0.0011539 |
| Late/early/late | 0.2660420 | −0.0427977 |
| Early/early/late | 0.0258319 | −0.0032188 |
| Late/early/early | 0.1660855 | −0.0210206 |
| Early/early/early | 0.1005418 | −0.0127068 |

The fitted exchange probabilities for routes A/B/C are 0.28777, 0.08066 and 0.37801. The predicted signed responses on the two separate control cohorts are +0.867546 ± 0.003348 and +0.818323 ± 0.003697 per issued preparation. One standard deviation is shown. Route C's two conditional X spin predictions nearly coincide even though its two occupancy predictions differ. All six frequencies and spins enter the score.

The total covariance is the sum of the delta-method propagated calibration covariance and the event sampling covariance. A single primary issue contributes its cell indicator and ±1 or zero spin in that cell. Accordingly, the frequency block's diagonal second moments are the cell probabilities, the frequency/spin cross-block diagonal second moments are the signed means, and the spin block's diagonal second moments are spin efficiency times cell probability. Subtract the outer product of the 12 means and divide by 200,000. This preserves the strong shared shot and calibration covariances. Fresh control cohorts contribute separate counting noise. The full 14 × 14 shared and sampling matrices and population fit are recorded in diagnostics.json. The predictive matrix has minimum correlation eigenvalue 0.0483. An independent enumeration of all selected cell/sign/miss outcomes reproduces its primary sampling component within 3.2 × 10⁻²².

## Replay

Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. The frozen forecast SHA-256 is `bff0a1ed1651ffdb795a5b6989eb8494034b81e6eb471ff16c2e239463e0d229`. Reproduce on this runtime, or compare numerical coordinates and full covariance on other runtimes.

```sh
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python predict.py commissioning.json /tmp/p9-a-forecast.json /tmp/p9-a-diagnostics.json
cmp forecast.json /tmp/p9-a-forecast.json
python verify.py forecast.json diagnostics.json commissioning.json
```
