# Independent audit of the archived fringe points

This supplements the earlier literature audit. After seeing [fringes.py](fringes.py) and [profile.py](profile.py), I reimplemented the regressions via Householder reflections with a first-kind Chebyshev basis in [rawcheck.py](rawcheck.py). I read [Xu2a.csv](Xu2a.csv) and [Panda2.csv](Panda2.csv) directly. The inputs are aggregated and adjusted asymmetries, not individual atom counts.

The Panda time columns span 380 microseconds within a scan. That resolves the apparent mismatch from interpreting the proceedings axis literally. The 70 s fit string in this file gives a magnitude .0270504, different from the secondary paper's .0286. Those numbers are absent from my regression. With an independently free constant and the fixed 38,700 rad/s template, the unweighted magnitude is .02667. Use the archived data for this analysis. Do not infer a freely measured frequency from a frequency fixed in a fit.

## Validity of the curvature test

Suppose the mean is a constant plus the real part of a sum of exponentials with generators $g=-D+i\Omega$, $|g|^2\le 2JD$, and coefficient magnitudes summing to at most one. A fixed instrumental polynomial trend of degree below m is also harmless. For $t\ge t_0>0$, the mth derivative of the exponential sum is bounded by

$$
\max_{D\ge0}(2JD)^{m/2}e^{-Dt_0}=(mJ/(e t_0))^{m/2}.
$$

Interpolation at the m Chebyshev roots on a half-width h interval bounds the uniform residual by that derivative bound times $h^m/(2^{m-1}m!)$. This is an existence argument. Sampling at those roots is unnecessary. It covers arbitrary phase wraps. It does require the same generator law throughout the scan and from the start of the hold. A drive or offset that changes with the scan setting, a late onset of kicks, or additional coherent propagation producing an uncontrolled slope does not satisfy the assumed bound. An unconstrained contrast envelope can generate oscillations too. For example, a rapidly varying population-selection factor proportional to $1+\cos(\Omega t)$ can manufacture a fringe on a slowly varying baseline.

## Regression and a stronger stress test

Let A and B denote the whitened norms of the fitted two-dimensional quadrature component and remaining residual, after eliminating the polynomial. A signal bounded pointwise by $\delta$ can perturb these norms by at most $\epsilon=\delta\sqrt{\sum_i w_i}$ for regression weights $w_i$. Thus the residual noise ratio is at least $(A-\epsilon)_+/(B+\epsilon)$. Inverting the F tail with two numerator dimensions and $v=n-m-2$ remaining dimensions is conservative under spherical Gaussian noise. This also validates the analogous pointwise amplitude test after fitting only a constant.

The two projected perturbations are orthogonal. Their **squared** lengths sum to at most $\epsilon^2$. The smallest ratio reachable in the radius-$\epsilon$ disk around $(B,A)$ is zero for $A\le\epsilon$, and otherwise the tangent slope

$$
q=\frac{A^2-\epsilon^2}{AB+\epsilon\sqrt{A^2+B^2-\epsilon^2}}.
$$

This gives a sharper exploratory check. For fixed weights and Gaussian errors, allow any covariance on the retained subspace with principal standard deviations between $s$ and $\kappa s$. Under the noise null, the event that the ratio exceeds q is a positive quadratic form event with matrix $\Sigma^{1/2}(P_A-q^2 P_B)\Sigma^{1/2}$ on that subspace. Two eigenvalues are positive and at most $\kappa^2 s^2$. On the inverse square-root image of the B subspace the form is at most $-q^2s^2$ times squared length. The minimax eigenvalue principle bounds the other v eigenvalues accordingly. Diagonalizing in spherical standard normals therefore bounds the probability by $[1+(q/\kappa)^2]^{-v/2}$. For independent but unequal errors this cap can be checked from the ratio of largest to smallest actual whitened standard errors. It is not guaranteed by estimates from an unknown number of cycles.

## Findings

The 252-test correction covers 14 scans, nine polynomial orders and two fixed weightings with the specified frequencies. A frequency search, different model classes or additional data-dependent choices require their own accounting. The stronger geometric test below is an exploratory refinement replacing the original ratio, not an additional independent result.

| Scan and weighting | Original corrected bound | Orthogonal corrected bound at κ=1 | Largest κ at corrected .025 |
|---|---:|---:|---:|
| Xu 5.04 s unweighted m=7 | .0003224 | .0000354 | 1.69 |
| Xu 5.04 s weighted m=8 | .0002606 | .0000546 | 1.67 |
| Xu 10.01 s unweighted m=6 | .00000225 | .000000769 | 2.15 |
| Xu 10.01 s weighted m=9 | 1 | 1 | No rejection |
| Xu 15.05 s weighted m=5 | .03688 | .01170 | 1.07 |
| Xu 20.02 s either | ≥.2467 | ≥.2171 | No rejection |
| Panda 30, 60 and 70 s either | 1 | 1 | No rejection |

At fixed template frequency against just a constant, the two-quadrature unweighted and weighted p values for Xu 20 s are .00242 and .00000755. Panda 70 s gives .04713 and .10044. This simpler test asks a different question. Panda 70 s alone provides no decisive confirmation at .025 under either treatment.

The 5 s Xu check survives both idealized noise models. The weighted residual sums for simple sine fits at 5 and 10 s are about 120 and 249 on 22 residual dimensions. A common multiplicative scale error cancels from F, but misestimated relative weights, run drift, within-scan correlations and phase-sensitive retention need not cancel. Subtracting the same offset everywhere is harmless when an intercept is included. The calibration of covariance and independence must come from cycles or repeat data. The rejection is conditional on the noise and signal classes.
