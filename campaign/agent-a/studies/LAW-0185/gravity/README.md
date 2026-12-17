# Gravity · Calibration and finite-density bias

**The same event density does not force the same Newton coupling.** On the sprinkled orders the curvature response fails the 10% accuracy target even when its sampling spread is below 10%. The [Euclidean rival](euclidean.md) admits an exactly gauge-invariant free metric action with the same leading light cone. The charged histories alone select neither that gravitational action nor its normalization.

[Design](design.md) · [Smearing and finite means](derivation.md) · [Measurements](estimate.log) · [Count forecast](forecast.log) · [Additional check for #405](lattice.log).

## What did the order measure?

Use the exact [shared samples](../common.py) in 1+1 then 3+1, no fixed tips. A local Benincasa–Dowker–Glaser action counts pairs by the number of intervening events. We average over retaining each event with probability e, analytically conditional on every history. This introduces an effective length ℓ/e^(1/d). The geometric action is reported in externally normalized length units to compare to the continuum. No fit to the target curvature is used.

The unsourced 4D action on this flat diamond approaches the area of its joint, **not a bulk response to curvature**. To isolate the latter, keep the same causal order and perturb the local thinning probabilities according to a conformal factor 1+bT², where T is time relative to the diamond center. The joint remains unchanged. Compute the derivative at b=0 including the effect of intervening events. A uniform factor is a second probe affecting only the continuum joint. This first-order calculation tests the metric dependence of the *mean over sprinklings*. It supplies no dynamical spin-two propagation.

At Poisson mean 2048, 24 independent histories, e=1/16, x=128 expected retained points. The standard deviation measures history-to-history variation, the error of the mean is SD/√24.

| Observable | Sample mean ± error | SD | Finite prediction | Continuum |
|---|---:|---:|---:|---:|
| 2D flat | 1.718 ± .849 | 4.157 | 2.000 | 2 |
| 4D flat | 9.299 ± .113 | .554 | 9.115 | 4π |
| 4D curvature slope | 2.462 ± .164 | .806 | 2.207 | 4π |
| 4D uniform slope | 24.455 ± .996 | 4.877 | 22.724 | 8π |

The 4D flat and curvature probes pass the single-history spread threshold, at 4.41% and 6.41% of the continuum signals, and **fail the mean threshold** by deficits of 26.0% and 80.4%. The flat standard deviation falls from 197.53 unsmeared to .554 at this smearing. A finite-density forecast explains the bias. At full density 2048 the analytic curvature deficit is still 45.6%. In the tested high-count regime x≥512, the expected deficits first drop below 10% at integer x=2,186 for the joint and **x=189,312 for curvature**, or a parent mean of 3,028,992 at e=1/16. This is a bias calculation. It does not ensure the variance passes. Fixed e is particularly hazardous in 2D where the measured SD grows from .467 to 4.157 over these three sizes.

The [complete table](estimate.log) includes fixed-count sprinklings and regular product orders. With 625 events in 4D at e=1/16 the product grid gives 30.471 versus 7.399 ± .114 on the fixed-count sprinklings. These use the same assumed volume per count. The product order fails as a substitute for the Minkowski order in this action. Of the Poisson and fixed-count checks against finite means, the unsmeared 2D fixed 625 sample misses by 3.024 nominal errors (−271.33 ± 90.39 against 2). Keep this miss. The comparisons span correlated tests and the error rule has no simultaneous coverage guarantee.

## Two different comparisons with LAW-0173

In 4D with ℏ=1 let M²=1/(8πG). Weight the geometric BDG action by M². Writing κ=M²ℓ², the unsmeared dimensionless phase is κ times (4/√6)(N−W_int) with W_int=N₀−9N₁+16N₂−8N₃. Nothing in the measured interval counts fixes κ. Use κ=1 as an explicit benchmark.

* The [oscillator realization](../../LAW-0173/README.md) with two symmetric channels gives the W_int part with κ=1. At fixed N the remaining phase is constant. At fluctuating N it acts as a count term. Passive normal ordering can erase that curvature coefficient while preserving single-particle dynamics.
* The separate [covariant field induction](../../LAW-0173/induction.md) gives M_ind²ℓ²=W_field/(24π) for its massless proper-time prescription. W_field counts real scalars with weight 1−6ξ, Weyl fields with +1, and gauge vectors with −4 including the contact term. It is distinct from the signed interval sum. For positive W_field the ratio is **G_ind/G_BDG=24πκ/W_field**.

| Spectrum or prescription | M_ind²ℓ² | G_ind/G_BDG at κ=1 |
|---|---:|---:|
| Symmetric two-channel oscillator | 1 | 1 conditionally |
| Minimal Standard Model, W=1 | .01326 | 75.398 |
| Adding three sterile Weyl fields, W=4 | .05305 | 18.850 |
| One minimally coupled complex scalar and one vector, W=−2 | −.02653 | fails sign |

The last row is a continuum comparison if those light fields are the whole spectrum. It is not a determinant measurement on the random graph. Changing ℓ leaves the ratios fixed. Changing κ alters them with identical order statistics under the prescribed sprinkling law. A theory summing over orders with this phase could distinguish κ, but that additional dynamics has not been given. Even calibrating κ by the noisy curvature slope requires an independent physical response and a finite-density correction.

**Time and distance.** Open interval sizes use order and count. The comparison inserts the region's duration, dimension, continuum volume and time-dependent source. A global rescaling of all lengths and durations by s and density by s^(−d) preserves the input order distribution. Neither a duration standard nor a length standard has independently emerged. A fundamental metric generating the same records remains possible.

## Reproduction and sources

Run `bash replay.sh` with the parent dependencies and x86-64 g++ with POPCNT. It regenerates the interval histograms using bit intersections and compares selected examples to sparse matrix multiplication. [Per-history data](samples.dat) list dimension, kind, target, replicate, realized count, retention code (0 to 4 for 1, 1/4, 1/16, 1/√n, 16/n), geometric action, then curvature and uniform derivatives for 4D Poisson. The script checks eight [Lean identities](Intervals.lean), 13 Z3 tests plus two on the lattice, independent subset enumeration, symbolic identities, numerical logs and the histogram digest. Neither the numerical samples nor the continuum action conjecture are kernel proofs.

The requested comparison follows Agent B's step-back and later #405. Interval and joint conventions follow [Buck et al.](https://arxiv.org/abs/1502.05388) and [Machet and Wang](https://arxiv.org/abs/2007.13192). The conformal test uses the geometry of [Dowker, section 2](https://arxiv.org/abs/2007.13206). The count thresholds refer to our finite-size kernel evaluation for that specific perturbation.
