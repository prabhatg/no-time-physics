# What the ratio identifies

[Original design](plan.md) · [Target values](transfer.log) · [First interval pass](bounds.log) · [Refinement](refine.log) · [Finite profiles](ex.log) · [Single ratio](gain.log) · [Combined test](channel.log)

## Conditional separation

For the point target at R=1, unit station spacing, ω=2.5, define ρᵢ=Kᵢ/K₁, in local μ units. The synthetic centers are

| Placement | ρ₂ | ρ₃ |
|---|---|---|
| Same | .178739 − .126446 i | .008172 + .119050 i |
| Split | −.252059 + .421232 i | −.073617 − .330509 i |
| Massless only | −.288312 + .484991 i | −.091278 − .373421 i |

For either of the first two generating assignments, suppose an observation is within .001 in complex modulus of each target and a fit must be within .001 of the observation. Give fits R between .25 and 8 inclusive, common spacing 1±.001 and relative frequency error .001. **Neither competing model can fit. Even the correct placement must have .953125 < R < 1.046875.** This is a worst-case exclusion for those targets. It is not a confidence interval, a lower bound on resolution or a guarantee at arbitrary R. A record with an unmeasurably small denominator is unresolved. The fit uses a dimensionless frequency relative to externally calibrated pole masses and a baseline in compatible units.

[One ratio alone](gain.py) gives the same exclusion using ρ₃. This was discovered after the two-ratio test. In [the combined test](channel.py) that single observation is W₃/W₁ with an extra reference multiplier C₁/C₃ on each side, whose real and imaginary parts can depart from 1 and 0 by .0005 each. True frequency and two true spacings independently have relative uncertainties .00004 and .00002. Fits keep the looser .001 bands, now with independent spacings, subject to the stated reference constraint. Identical uniform spherical profiles of radius up to .01 are allowed. Every tested domain is still excluded. The [local order design](order/README.md) meets the stated true calibration tolerances conditionally. It needs independent access to marks, geometry, phase and a stable density. It supplies no guarantee for the .001 final complex measurement.

## Proof by exclusion

[Arb](bounds.py) uses 120-bit interval arithmetic. Every box encloses a possible complex vector u,v,z. Reject it only if |z−ρ₃u| > .002 |u| or the corresponding test for v. The .002 comes from the triangle inequality. The one-ratio variant drops the v exclusion. The extra reference multiplier is folded into z. Inputs use exact decimals enclosed by Arb, with dyadic box splits. Independent spacing intervals can be overbounded by d for probe 2 and 2d for probe 3, each evaluated over the full band. In these extensions the spacing argument of the splitter is ignored. Redundant subdivisions cost time but never exclude a possible pair.

The direct opposite-leaf subtraction produced two unresolved domains at the 80001-box limit. The [refinement](refine.py) changes only the enclosure. Set a=√(s−ω²), c=√(t−ω²), z=ar, δ=(t−s)r/(a+c) and P the massive polynomial. Then

    [exp(−δ)P(z+δ)−P(z)]/δ
      = 4(2z+δ+3)/3 − 2(ωr)² − H(δ)P(z+δ),
    H(δ) = (1−exp(−δ))/δ = ∫₀¹ exp(−uδ) du.

Use monotonicity for H and evaluate the split massive term as −B√s + s(B√t−B√s)/(t−s). This avoids subtracting two broad intervals with large coefficients. All original domains close in at most 1435 boxes each. The combined variant needs up to 10659 per domain. Only the fixed linear model and its error budgets are certified.

## Finite probes

The separated scalar Green function averaged over either ball of radius b is multiplied by F=3(y cosh y−sinh y)/y³ with y=λb. Integrate the radial Green function over angles then over shells. Derivatives commute with the separated convolution. Two equal balls give F². Its power series in h=y² starts with 1+h/5+3h²/175. For |h|<.00072 over these tests, F itself has coefficients 6(n+1)/(2n+3)! for hⁿ, with ratio at most 1/10. Bounding the tails and differentiated tails geometrically gives F² in [.99987,1] massless and [1,1.00015] massive, and derivative in squared mass between 0 and .00002001 for massive modes. These bounds and the mean-value theorem supply the extra divided difference in [ex.py](ex.py). The [reference check](channel.py) bounds |C₁/C₃−1| by .00004 sup|C′|/inf|C| with identical profile and frequency, below .0005 for both local models at the true spacing precision. Looser independent arm priors alone need not imply this constraint.

The point approximation can fail. Radius .05 shifts a same-site ratio by .00157, and .1 shifts a split ratio by .00128. Arbitrary internal stresses, screening and higher multipoles are outside the certificate.
