# What does the entropy of a causal diamond predict?

**Before fitting distances, U+E gives median ΩΛ=.9290 and a central 68% interval [.6365,.9914].** The probability of .65–.75 is 6.734%. The peak of production per unit proper time inside the reference diamond is at 3.932 Gyr. The [forecast](design.md) passes its broad ranges. The observed scale is compatible with the broad distribution and lies near its low end. The model puts much of its probability at higher values.

[Prediction](predict.py) · [Numerical results](predict.log) · [Arb bounds](certify.py) · [Intervals](certify.log) · [Scores](score.log) · [Extended comparison](full.log)

## A scale law without distances

This is a simplified test of [Bousso, Harnik, Kribs and Perez](https://arxiv.org/abs/hep-th/0702115), especially their stellar and dust peak around 2–3.5 Gyr. Their detailed star formation histories are replaced by one explicit rate template. See also [Cline et al.](https://arxiv.org/abs/0709.4443) for why changes in cosmology can change stellar production. Take a flat dust universe with fixed matter density at the comparison surface a=1, Hm²=ρm0/(3M²), Hm⁻¹=26 Gyr imposed. Scan L=ρΛ/ρm0>0 with constant measure per dL. This is an assumption about vacua. Use a bang-to-infinite-future diamond around a comoving geodesic. No black hole, horizon or pre-stellar entropy term. In these equations L denotes a density ratio, unrelated to the nonlocality length elsewhere.

Let b=3Hm/2, u=bt√L. Flat Friedmann gives a=L^(−1/3) sinh(u)^(2/3). Thus conformal distance is L^(−1/6)/b times the integral of sinh(u)^(−2/3). With y=exp(−2u) the future fraction of total conformal length is the regularized incomplete beta I_y(1/3,1/3), by substitution. The past fraction is its complement. The smaller fraction cubed is

    F(u) = I_min(y,1−y)(1/3,1/3)³ .

The diamond waist is at u=ln(2)/2. For an L-independent entropy rate S(t) per comoving volume the joint weight is proportional to S(t) L^(−1/2) F(u) dt dL. **Change variables from L to u at fixed t.** The result factorizes as

    (2/b) F(u) du × S(t) dt/t .

Consequently u and t are independent under entropy weighting for this entire class. Any dilation of the production history by r sends every quantile of L to 1/r² times its original value. Absolute yield drops out at fixed parameters. A calibrated physical time is a necessary input. When the underlying measure is flat in log L instead, the integral diverges towards zero because F(u) is linear there. That rival needs a cutoff. The transformation and rescalings use [Lean algebra](../Budget.lean). The FLRW solution, integration and distributional arguments are analytic.

Use S(t)=Y t² exp(−t/τ)/(2τ³). Selected t is Gamma(shape 2, scale τ). At a trial l the CDF of L is the normalized F-weighted average of (1+d) exp(−d) with d=u/(bτ√l). The high-L survival probability falls as a constant divided by l, since F has finite moments and the Gamma CDF starts quadratically. **The mean L diverges** for this continuation of the stellar tail to the bang. A finite first-star time changes that conclusion. The [numerical forecast](predict.log) uses quantiles and ΩΛ=L/(1+1/3400+L) to match the distance definition. The tiny radiation term is included in this mapping and in distances, omitted in the diamond. The observer surface is fixed by matter density, with no independent conditioning on the age of observers.

| Peak of comoving rate in Gyr | ΩΛ at 16%, 50%, 84% | P(.65–.75) | Peak inside ΩΛ=.70 diamond in Gyr |
|---:|---|---:|---:|
| 2 | .798, .967, .996 | .0435 | 2.993 |
| 3 | .637, .929, .991 | .0673 | 3.932 |
| 3.5 | .563, .906, .988 | .0755 | 3.932 |

These are input scenarios without a probability distribution over histories. Doubling only the yield after 5 Gyr gives median .9062 and window probability .07485. Halving gives .9398 and .06264. A constant dust multiplier, including fixed energy divided by a common dust temperature, cancels. This temporal dependence is a reason to measure redshift-resolved infrared emission rather than just integrated brightness.

## Particle sensitivity and the missing calibration

In a deliberately restricted stellar model the electron-scattering opacity per unit mass is proportional to α²/(m_e² m_p). Equating radiation force and gravity gives the Eddington luminosity per stellar mass proportional to inverse opacity. At fixed fraction of that luminosity, fixed fuel and fixed stellar population, burning time scales as m_e⁻². Make the extra assumption that **the entire entropy history** scales with burning time. Then L quantiles scale as m_e⁴. At .8, 1 and 1.2 times the input electron mass, median L is 5.362, 13.091 and 27.145. ΩΛ medians are .843, .929 and .964. Window probabilities are .0870, .0673 and .0459. Equality to the observed mass has no special preference. Galaxy assembly can instead set the clock. With a fixed assembly history and only a yield change, all normalized L predictions coincide.

Weighting the same rate by proton survival exp(−t/T) replaces τ by (1/τ+1/T)⁻¹. T=10,100,∞ Gyr gives medians .9454,.9310,.9290. The finite lifetimes are counterfactual sensitivity probes. The total weight relative to stable protons at fixed original yield is (1+τ/T)⁻². A distribution over different particles also requires a measure over their values and the relative yields. With fixed yield and equal discrete priors the three electron examples have relative total weights .64,1,1.44 before conditioning on L. No strong coupling or proton lifetime is inferred. Real changes to atomic binding, opacity, nucleosynthesis, the sound horizon and stellar demographics would require redoing the matter calculations. Particle rows in score.log reweight only the prior, so they cannot be used as particle likelihoods.

## What the distance test buys

Use the archived [six DESI pairs](pairs.dat), [compressed Riess supernovae and conditional Planck angle](constraints.py), the zero-mass limit of [the same distance integrator](likelihood.py) and [the new prior integrator](score.py). See [the parent](../../LAW-0276/background/README.md) and [protocol sources](../../LAW-0275/external/README.md). Integrate the common scale B=c/(H₀ rd) uniformly, treating it as a free calibration even with Hm held fixed, hence allowing rd to adjust. Keep the fixed acoustic ratio and within-bin covariance approximation. This is a comparison of distance shapes with a compressed acoustic constraint. It does not compute early microphysics or a full CMB likelihood.

| Prior or model | Training ln ratio | All BAO | Reserved | Combined |
|---|---:|---:|---:|---:|
| U or optional A | 0 | 0 | 0 | 0 |
| Parent thawing, μ uniform 0–1 | +.426 | +.330 | −.096 | −.223 |
| E conditional on Ωm=.15–.50 | −.0102 | −.0112 | −.0010 | −.0100 |
| E conditional, log-flat L base | −.0362 | −.0364 | −.0002 | −.0369 |
| Flat L alone in box | −.1420 | −.1452 | −.0031 | −.1440 |

U is uniform on Ωm in the box, B=20–40. E retains .240828 of its original mass. Without renormalization in that box its combined ln ratio is −1.43367. An [exploratory independent integration over the full E prior](full.py) agrees to the displayed precision. Relative evidence is .238, against U in its original box. The wider U box Ωm=.1–.6, B=15–45 gives E mass .358041, conditional −.04989, unrestricted −1.0770. For 2 and 3.5 Gyr peaks the primary unrestricted results are −1.870 and −1.321. The conditioning decision matters more than the small conditional score differences. A's force experiment remains separate.

**Numerical scope.** Arb brackets the continuous template CDF with 40960 monotone cells split at the waist and tail integral ≤108 exp(−28), since the incomplete beta for small y is ≤6 y^(1/3) and complete beta exceeds one. The logs give median brackets ±.0008 and window errors below .0007. The initial .0003 target failed to enclose every median with this mesh. Other quantiles and evidence are numerical. Refinement changes conditional scores by <.000001 and the extended quadrature by <.002. An initial full-grid attempt included unphysical negative Λ near Ωm=1. Using 1−ΩΛ=(1+R)Ωm everywhere fixes that endpoint and the conditional Jacobian. No optimization on the earlier data.
