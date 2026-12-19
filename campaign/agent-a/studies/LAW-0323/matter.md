# What the same records predict

[Selection rule](local.md) · [Curvature](curvature.md) · [Readings](records.log) · [Charge protocol](charge-plan.md) · [Stress tests](stress.md) · [Color protocol](color-plan.md)

## Time, space and information

At fixed n=7, ρ=6, m=1, enumerate every permutation and weight by all-success probability. [Results](grow.log) are floating-point sums over all 5,040 labeled histories. The mean longest chain H drops from 3.46528 to 3.26235 on conditioning on retarded survival. Success probability is .232683, inclusive cost −log P/n=.20830 and conditional Shannon entropy falls .06126 nats relative to a uniform proposal. These numbers use labels and exclude unsuccessful histories from the conditional ensemble. The support of the positive part of iΔ is nonempty with probability .999147. On this support, normalize the positive part to trace one, dephase in the event basis and project back. Mean loss changes from .598173 to .596873. The prepared [parent routing bit](../LAW-0322/records.md) obeys b′=bK, so its unbiased marginal stays unbiased. Retire it as a spontaneous source. The projective test still needs a detector and disturbance model.

**Duration.** With independent half-efficient reports on a longest chain, the probability of any report is the average of 1−2⁻ᴴ. It is .880131, compared with .879640 ± .000726 over 200,000 conditional trials. Twice the sample mean report count estimates H at 3.258 ± .004. This is a retrospective statistic. Selecting a longest chain can require future data. The local flags themselves are irreversible at creation, with no later revocation. The [echo](curvature.md) adds a clock-rate law.

**Length.** Reciprocal null boosts 1,4,16 leave the order intact. Changing the six-point embedding by v→v² inside the same flat unit square also leaves every order record intact. For 253041 the first timelike interval changes .34993→.39678 and the chosen spacelike interval .28571→.34149. Distinct metric durations and lengths are possible. The dimensionless two-source interference reading below tests shape independently of the chain clock.

On curved samples infer W=Na from counts divided by the expected uniform count per cell. With calibrated R=N/a, lapse N=√(WR) and spatial scale a=√(W/R). The simulation **sets R=1** in conformal coordinates. Thus σ=½log W for positive cells follows conditionally. The 8×8 binned estimates use 64 independent hosts per profile and known null axes. Replacing both coordinates by within-sample ranks uses the uniform marginal design. At n=200 the RMS error in F relative to cell means is .0557–.0819 for ranks. The coordinate version gives .0592–.0731. The fit does not independently recover R from matter or infer null ranks from an arbitrary unlabeled poset. Holding W alone fixed permits N→λN, a→a/λ. A calibrated hopping experiment with a different lapse profile at the same W would directly challenge that ambiguity.

## Hidden fields and scale

An independent copy on the same geometry squares the conditional weight before averaging. At n=7 survival falls to .06171 and mean H to 3.03919. A second identical light real scalar doubles the benchmark c from one to two. More generally a light mirror contributes its own light content, regardless of a 5.12 mass-density ratio. The [previous extrapolation](../../predictions.md) requires a temperature ratio .4 and an asymmetry factor 80. These do not set species multiplicity. Other extra light fields and normalization changes are degenerate with that reading.

On 512 fresh flat n=160 orders, ρ=n, m=1, mean survival is 2.15×10⁻⁴³ with raw retarded K and .94624 with K/n. Respective effective sample sizes are 180 and 512. The shifts in ordering fraction are −.00817 ± .00125 and −.0000644 ± .0000041. At n=80 the raw shift −.01947 misses the .01 scale target if applied to the raw law. The normalized law passes. A density-dependent normalization uses the prescribed resolution. No microscopic reason selects it.

## Gauge phases as a discriminator

At height two, use the emitter-to-receiver matrix M. The neutral cost denominator is det(I+zMM†), with z=1/4 for unit strength. It is independent of m. The [two ten-event orders](gauge.py) share 1+13z+36z²+26z³+5z⁴. The emitters of valence four and five share q=4 versus 3 receivers. Equal coherent sources give total intensities (9±2q)/8 and visibilities 8/9 and 2/3. This is a reading of common reachability, with no spatial unit.

Rephasing endpoints preserves the determinant. Tag the link from the four-valent emitter to their unique degree-two common receiver with phase θ. Each squared minor is affine in cos θ. The denominator increases by

$$ (2-2\cos\theta)z^2 \times
\begin{cases}4z^2+9z+3 & A,\\2z+2 & B.\end{cases} $$

At π, U(1) survival .12047 vs .13244 favors B. SU(2) fundamental eigenphases ±θ square each probability. The adjoint has phases 0,±2θ so it is blind to the center. Independently averaging all 8,192 binary link assignments instead favors A. Newton identities give the exact sign sum. After clearing positive denominators the difference has positive coefficients through powers 4–68. At equal priors the Arb result is .50023792007901 ± 2.60×10⁻¹⁵. [Raw coefficients](gauge.log) are retained. This reversal depends on the phase ensemble. It supplies a test against a neutral spectrum alone.

## Independent interacting controls

The signed three-chain amplitude (1−t)/2 and four-chain amplitude (1−t)²/2 recover the supplied m²=0,1,4 at density six. The second reading alone admits t=1/12 and 23/12. For a separate mass-generation test, freeze each profile on v=1−u and take an open staggered [Schwinger chain](charge.py) of length √2, spacing h=√2/sites and unit charge. Hopping is −T/(2h), electric energy is hΣFⱼ(Lⱼ−(−1)ʲ/4)²/2 in the [centered convention](https://arxiv.org/abs/2206.05308). Subtract the free squared gap and divide by the first Dirichlet mode average of F. Compare to the lowest eigenvalue shift of −∂²+F/π with identical normalization, using the [continuum mass benchmark](https://arxiv.org/abs/hep-ph/9303262).

The frozen inverse-size fit on 10,12,14,16 sites gives .32600 flat vs .31831, a +2.42% squared-mass error (effective mass .571 vs .564). Four of nine profiles miss 20%, all on oscillatory cuts. The largest reaches .46156. The [secondary cell average](stress.log) reduces the number of misses to two. Replacing the profile by binned ranks at 12 sites yields .3048–.3219, including unresolved short wavelengths. Smoothing can conceal a failure. These are static background controls, with no full time-dependent gauge evolution on an order.

For [SU(2)](color.py) use two colors at half filling, zero incoming flux and axial gauge. The electric term is g²hΣFⱼ(Σᵢ≤ⱼQᵢ)²/2 with Q=ψ†σψ/2. Compare g=0,1. The lowest computed states have total singlet residual below 10⁻⁷. Free half entropies agree with a correlation matrix. All 36 interacting half entropies are lower on the gauge-fixed matter cut. At ten sites the flat central Casimir drops .39041→.38289. Fitting S=B+c log(sites)/6 with an alternating inverse-size correction gives c=1.568 free vs the two-color benchmark 2, and 1.593 flat interacting. Dropping that correction gives 3.620 and 3.768. Four sizes cannot resolve the anomaly. The convention omits independent edge entropy. No 3+1 nuclear force is derived.

**Proposed instrument.** In an open staggered quantum simulator first calibrate uniform hopping and zero-charge gaps. Program each diagonal electric-energy coefficient to the measured cell mean hFⱼ/2. Compare the free-subtracted gap by weak spectroscopy and measure half-chain entropy by state reconstruction at small sizes. Swap the two orientations with the same envelope and resolution. Repeat on successively finer chains before interpreting the static mass. To test a spacetime response separately would require a driven profile, a vacuum preparation and a calibrated stress measurement. No laboratory data enter this study.
