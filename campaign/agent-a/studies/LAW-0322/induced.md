# Does the whole-order cost induce the gravitational action?

[Protocol after B #684](B-plan.md) · [Pilot forecasts](pilot.log) · [Generator](induce.py) · [Fit and effects](fit.log) · [Additional control](extra.md) · [Regional entropy](region.log)

## Held-out design

Take uniform permutations inside a 1+1 null diamond at n=30,50,80 and density n per unit area. Three consecutive fixed strips by first-coordinate rank have counts (10,10,10), (17,17,16), (27,27,26). These marks are design inputs. No labels are discarded. Preserve ranks under positive reciprocal null boosts. Use interval histogram $N_k$ and the parent local convention $S=n-2N_0+4N_1-2N_2$. With $r=1-\epsilon$ the [smeared version](https://arxiv.org/abs/1309.3403) here is

$$ S_\epsilon=\epsilon\left[n-2\epsilon\sum_k N_k r^k(1-2k\epsilon/r+k(k-1)\epsilon^2/(2r^2))\right]. $$

The primary prior is $p\propto\exp(-.05 S_{.2})$. With cost C set $q\propto p\exp(-C)$. Count-only matter cancels. No source-dependent contact is added. Take either the [two-sided determinant cost](geometry.md) Γ or entropy of the positive eigenvalues of $i\Delta$ normalized to sum to one. The latter is the entropy of a one-particle mode distribution. Γ, mode entropy and the count-only model have zero fitted coefficients in the shift comparison. The chosen strengths and field normalization are additional hypotheses. At fixed n one cannot estimate a coefficient multiplying n independently of an intercept.

For each size, [pilot.dat](pilot.dat) uses 1,024 independent permutations to forecast $-\operatorname{Cov}_p(X,C)$. The pilot and previously frozen score precede 4,096 new draws. Tables [30](test30.dat), [50](test50.dat), [80](test80.dat) contain ordering fraction f, dimension, $N_0$ through $N_3$, longest chain, smeared and local actions, then Γ and mode entropy for each mass squared 0,.5,1, then sharp escape, purity, largest positive eigenvalue/n and support dimension at mass one. The effective dimension solves $f=\Gamma_{\rm Euler}(d+1)\Gamma_{\rm Euler}(d/2)/(2\Gamma_{\rm Euler}(3d/2))$. Report one paired SE from the norm of the difference of the two weighted centered influence vectors, with finite-sample correction. This is a self-normalized importance estimate. Pilot and test errors combine in quadrature.

## Mass one at fixed counts

| n | Predicted Δf | Measured Δf | Δ dimension | Δ links | Δ longest chain | ESS on |
|---|---:|---:|---:|---:|---:|---:|
| 30 | −.00597 | −.00624 ± .00030 | +.01753 ± .00085 | +.149 ± .026 | −.0935 ± .0051 | 3834 |
| 50 | −.00219 | −.00248 ± .00023 | +.00700 ± .00065 | +.483 ± .042 | −.0797 ± .0059 | 3824 |
| 80 | −.00068 | −.00076 ± .00015 | +.00214 ± .00042 | +.826 ± .059 | −.0496 ± .0057 | 3826 |

At 80, $N_1,N_2,N_3$ change by −.274 ± .045, −.361 ± .042 and −.299 ± .039. The empirical order entropy changes by −.0309, −.0312, −.0304 nats (SE about .0045). These estimate differences of entropy relative to uniform labeled sampling, with finite-sample bias possible. The mode-entropy rival predicts positive Δf of .00220, .00132 and .000824. Count-only predicts zero. The two costs agree with all 39 directional pilot forecasts that cleared three SE across seven statistics, two costs and three sizes. All 42 meet the permissive 30% or three-combined-SE magnitude gate. These are synthetic within-model predictions. The statistics are correlated. No observations select among models.

## Gravity control

At fixed matter concentration compare q with $v\propto e^{-C}$ on identical permutations. Separately subtract the analogous effect at zero matter, using u uniform. The latter interaction is $(q-v)-(p-u)$ applied to each observable.

| n | Action contribution to f at fixed Γ | Interaction in f | Action contribution to links at fixed Γ |
|---|---:|---:|---:|
| 30 | −.000396 ± .000031 | +.000025 ± .000009 | +.139 ± .004 |
| 50 | −.000626 ± .000040 | −.000016 ± .000012 | +.375 ± .011 |
| 80 | −.000599 ± .000045 | −.000004 ± .000012 | +.853 ± .023 |

The action and the matter tilt each change the sample. The coupling between their effects on f is unresolved at 80. Turning on the *local* unsmeared action gives on-ESS 154, 7 and 9 of 4,096. All fail the 10% rule. Those logged controls cannot support precision claims. The regression below uses the original uniform samples and is independent of that failure.

## Induced action fails the frozen criterion

Regress Γ on n and $N_0,\ldots,N_3$ at fixed n. First column is the extrapolated intercept per element, with no separate constant. Normalize the three other slopes by the $N_0$ slope. Parentheses in this table indicate one heteroscedasticity-robust SE, propagated by the delta method for ratios.

| n | Constant per event | Link coefficient | N1/N0 | N2/N0 | N3/N0 | Held-out R² |
|---|---:|---:|---:|---:|---:|---:|
| 30 | .2824 (.0019) | .00115 (.00057) | 11.00 (5.25) | 10.67 (5.17) | 10.49 (5.15) | .276 |
| 50 | .3329 (.0017) | −.00311 (.00037) | −1.29 (.24) | −2.02 (.31) | −1.61 (.26) | .131 |
| 80 | .3614 (.0014) | −.00334 (.00025) | −.49 (.10) | −.70 (.11) | −.68 (.11) | .086 |

The target is (−2,1,0). At 30 the denominator is weak, particularly for lower masses. Do not infer stable ratios there. The unnormalized contrasts against the target avoid division. At mass one the second contrast exceeds 14 SE at every size. At 80 the ratios for mass squared 0 and .5 are (−.43,−.66,−.65) and (−.46,−.68,−.67). No approach to the local sign pattern is evident. The coefficient per event is conditional on the chosen action and origin. A shift proportional to n cannot be detected within any fixed-n experiment. No subtraction is forced, and no observed cosmological constant follows.

Scores use the first 2,048 rows to predict the last 2,048, with regression errors estimated separately on all rows. Columns in fit.log are ordered by predictor count 1,2,2,5 for constant, local, smeared and unrestricted. At 80 the out-of-sample R² values are −.0011, .0257, .0719 and .0859. Gaussian residual AIC up to a common constant gives −6190, −6221, −6363 and −6398. The slight advantage of unrestricted slopes survives the parameter penalty. All four leave most variance unexplained. The [six-point obstruction](geometry.md) also applies to nonlinear predictors of the complete histogram. It does not exclude continuum induced gravity in a different class of states.

## A separate regional state challenge

Following the [Sorkin–Yazdi spacetime entropy construction](https://arxiv.org/abs/1611.10281) form the positive spectral part W of $i\Delta$ globally and restrict W and $i\Delta$ to the middle strip. Within the latter's support above absolute tolerance $10^{-9}$ solve $Wv=\lambda i\Delta v$ after projection. Use $\sum\lambda\log|\lambda|$ as an additional cost. The projected regional means are 1.69, 3.19, 5.54. ESS 3378,2856,2087. The ordering shifts −.00020 ± .00045, +.00005 ± .00050, +.00060 ± .00060 are all unresolved. In 3373,3930,3971 samples respectively W has weight along discarded directions. The result is projection-dependent. It cannot establish finite untruncated entanglement entropy or an area law. The earlier global mode entropy gives a different answer.
