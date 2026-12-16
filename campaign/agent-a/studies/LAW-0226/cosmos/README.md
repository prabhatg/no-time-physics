# Can signed counts predict an evolving equation of state?

[Protocol](plan.md) · [Arb and Z3](cosmos.py) · [All scores](cosmos.log) · [Replay](replay.sh) · [Agent B #486](https://github.com/prabhatg/no-time-physics/pull/486)

**A pressure history is missing.** The unsmoothed count prescription gives a distribution for a density proxy. An evolving fluid with a differentiable equation of state requires additional physics. Even interpreted as a coarse density record, the model gives much wider changes than the smooth benchmarks tested here. The comparison below uses the same conditional background as [LAW-0223](../../LAW-0223/vacuum/README.md). It does not fit observations or solve for the background.

## The record law

Use the flat dust plus constant-vacuum reference Ωₘ=.315, ΩΛ=.685 with radiation omitted. Normalize a=1 today. For a past tip at redshift z replace the upper limit 1 in the parent volume and radius integrals by b=(1+z)⁻¹ᐟ². Then

    g(x)=2/√(.315+.685x⁶),    r(x)=∫ₓᵇ g(v)dv,
    V(z)=(8π/3)∫₀ᵇ x⁷ r(x)⁴ dx,      f=V(z)/V(0).

The arithmetic uses the parent piecewise binomial quadrature with the center-to-right change bounding the fractional denominator variation. The omitted terms after degree n are bounded by g(center) times the geometric remainder. Since b≤1, the earlier absolute error bound applies. Independent grids (32,18) and (64,16) overlap at the fixed tested redshifts. Monotonicity and bisection give z=.18059791 ± 7×10⁻⁹ at f=1/2. This is a redshift in an imposed spacetime. Both duration and length scales use that background. A fundamental metric remains allowed.

Let N be the mean count today and K(f) the count in the same observer's nested past of mean fN. Normalize the signed density proxy by today's rms 1/√N. Then X(f)=[K(f)−fN]/(f√N). For f≤h the exact covariance is 1/h by shared increments. In the Gaussian process limit, X(f) has the same law as Brownian motion at parameter 1/f. Conditional on X(1)=y=.7210138631, the earlier value has the law y+W(s), s=1/f−1, for standard Brownian motion W starting at zero. The Gaussian covariance fixes the entire joint law. This is a diffusion-limit result. At a single earlier epoch, conditioning on K(1)=k gives the exact alternative K(f) distributed Binomial(k,f). Condition on the nearest integer k to N+y√N for the limiting construction.

At f=1/2 the earlier endpoint is negative with probability .23545049. The parent [LAW-0225](../../LAW-0225/vacuum/README.md) value .23602 conditions on a 10% interval rather than an exact present value. The probability of touching or crossing zero at any intervening time is twice the negative endpoint probability, .47090099, by reflection. Restricting to paths that stay positive gives the unnormalized density

    p₊(x)=φₛ(x−y)−φₛ(x+y),        x>0,

with φₛ the centered normal density of variance s. All sign and match probabilities below count crossing as a failure. The interval scores are certified for the diffusion prescription with the supplied inputs. A finite-count path error bound for this crossing event is not asserted.

## What would be needed for w(z)

With pressure wρ and energy exchange Q, conservation requires ρ̇+3Hρ(1+w)=Q. Any chosen w can reproduce the same smooth ρ by changing Q. If the source is literally a vacuum term proportional to the metric, its pressure is −ρ, and changing its density requires a compensating exchange. A causal count does not supply this exchange. With Q=0 and positive differentiable ρ, the formal inference is w=−1+d lnρ/[3 d ln(1+z)]. At finite N the count path jumps. In the diffusion limit a difference quotient of X across Δs has variance 1/Δs. There is no ordinary derivative. A smoothing scale, covariant stress model, perturbations, observer selection, and a feedback calculation of f are missing.

For positive paths one can still quote an **endpoint effective value** under separate conservation,

    w_eff(z)=−1+log[X(f)/y]/[3 log(1+z)].

Its cumulative mass through u on surviving paths is the integral of p₊ from zero to y(1+z)^[3(1+u)]. This is a bin statistic, with no assertion that the pressure exists along a rough path. The excluded paths cannot be silently discarded.

| z | f | Hit zero | Survives and w_eff < −1 | Survives and w_eff > −1 |
|---:|---:|---:|---:|---:|
| .1 | .67794 | .29552 | .22269 | .48179 |
| .180598 | .5 | .47090 | .10375 | .42535 |
| .3 | .32329 | .61824 | .04122 | .34055 |
| .5 | .16220 | .75105 | .01182 | .23713 |
| 1 | .03582 | .88947 | .00106 | .10947 |

## Comparison to the baryon acoustic oscillation hints

Use the published marginal means of w₀ and wₐ in [DESI DR2 Results II, Table V, p. 22](https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf#page=22) ([journal](https://doi.org/10.1103/tr6y-kpc6)). These are combinations of BAO, CMB and different supernova data. Each pair defines a comparator curve w(z)=w₀+wₐz/(1+z), with separately conserved density ratio R=(1+z)^[3(1+w₀+wₐ)] exp[−3wₐz/(1+z)]. The means define illustrative curves, without using posterior covariances. At the half-volume redshift the tests give

| Supernova set | (w₀,wₐ) | Instantaneous w | Interval w_eff | R | P(stays positive and within 10% of R) |
|---|---|---:|---:|---:|---:|
| Pantheon+ | (−.838,−.62) | −.933 | −.887 | 1.0580 | .04049 |
| Union3 | (−.667,−1.09) | −.834 | −.753 | 1.1311 | .04469 |
| DESY5 | (−.752,−.86) | −.884 | −.820 | 1.0940 | .04257 |

All three interval means are above −1 here. The unsmoothed model puts only .42535 of all paths on that side without hitting zero. The 10% gate integrates p₊ from .9Ry to 1.1Ry. Even conditional on survival only about 8% land inside a given band. None of the five tested redshifts passes the directional or size gate. The backgrounds already differ, and no survey likelihood, noise covariance, nuisance fit, sound horizon or perturbation model enters these calculations. No observational Bayes factor follows from these published means.

## Explicit synthetic Bayes factors

Postulate two direct density records, both in units of today's rms, observed at f=1 and 1/2 with independent Gaussian errors of standard deviation e. Use y as the measured present record here, so its true value remains uncertain. The signed diffusion has latent present prior Normal(0,1) and independent earlier increment of variance 1. The constant has shared latent prior Normal(0,a²), no increment. Write v for present prior variance and j for increment variance. With u=e² the conditional predictive law for the earlier noisy record is

    Normal(v y/(v+u), u+v u/(v+u)+j).

The conditional factor divides that density at (v,j)=(1,1) by its counterpart at (a²,0). The joint factor multiplies by the present prior predictive density ratio Normal(0,1+u) over Normal(0,a²+u) at y. Use equal model odds. These scores concern signed densities, including all crossings. The constant is drawn once for both epochs.

| Synthetic earlier record | e=.1, a=1 | e=.3, a=1 |
|---|---:|---:|
| Same as today | .13986 | .38700 |
| 1.05804 times today | .14819 | .39350 |
| 1.13109 times today | .18019 | .40680 |
| 1.09401 times today | .16040 | .39931 |
| Opposite sign, same magnitude | 1.487×10²¹ | 43.15 |

With a=1 the two factors agree. Broader constant priors can reverse the joint comparison. At a=10 and e=.3 the 1.09401 case gives .39411 conditional and 2.98307 joint. Only the deliberately sign-reversed pair reaches the factor-ten gate consistently across a=1,3,10 and both noise levels. This cannot be used as a data preference for time variation.

For the conditional Gaussian mean the Fisher information is 1/variance. For a free increment variance j it is 1/(2 variance²) in the interior. A single pair cannot distinguish j from an unrestricted increase in earlier instrumental variance. At fixed assumptions the conditional error exceeds √[2 variance log(2/δ)] with probability at most δ. For multiple hypothetical independent histories the fraction of successes in a sign test has Hoeffding radius √[log(2/δ)/(2m)] for m histories. Nested pasts or overlapping sky regions do not provide independent repeats. The same Brownian increments support the exact simultaneous zero-crossing probability above. The rough path and exchange degeneracies prevent identification of a physical w(z) from these statistics.
