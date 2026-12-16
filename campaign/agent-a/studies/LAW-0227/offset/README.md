# Can an offset survive a gain that follows matter?

[Protocol](plan.md) · [Likelihood and checks](offset.py) · [Synthetic order counts](counts.csv) · [Scores](offset.log) · [Sensitivity protocol](drift-plan.md) · [Gain attacks](drift.py) · [Sensitivity results](drift.log)

**Decision.** Four preparations of the same registered pair of cells can distinguish a displaced, stationary hidden source from any constant gain in either cell. However, a local conversion of just 2/29 of the visible dose into extra co-propagating invisible stress in one cell, together with a change of local gain and baseline, reproduces all the readings with no actual offset in the visible-on state. The extra stress needs an additional power source. This is an identifiability test in a null laboratory analogue. It does not infer a dark matter density from astronomical data.

## From the order to a likelihood

Replace the independent hit model in [LAW-0226](../../LAW-0226/dark.md) with two registered cells i=−,+ at normalized positions ±1. Each preparation uses the symmetric [LAW-0225 impulsive disk](../../LAW-0225/records.md). Supply a marked central geodesic, equal halves and the shock tag. Use hw=R²/100, so the waist stays inside the disk for t≤1.6. In each cell prepare, in random order on fresh patches, a visible-off shot, the target visible beam, a common pilot and a half-strength pilot. The previous geometry gives

    tᵢ(v)=gᵢ(Hᵢ+v),       F(t)=(4−t)/(4−2t).

Here H is invisible incident stress and v is 0, Vᵢ, P or P/2. Each unknown positive g includes 4Gh/R² and stress normalization. No equality of gains, event rates or target visible strengths is supplied to the estimator. The assumptions are invariant g and H within each cell, additive stress of the same profile, identical pilot stress across cells and a calibrated half dose. The visible beam must be removed without removing the hidden beam. A random setting order alone cannot ensure that exclusion. No independent stress-hit observations are used.

Count all N interior events and the A,B events in the two half intervals, excluding fixed tags. N overlaps both halves. For a Poisson order the **disjoint** counts A, B and N−A−B have means λ/16, λ/16 and λ(F−1/8). In particular Cov(N,A)=λ/16. The unreported λ may vary by preparation. Conditional on N,

    A+B ∼ Binomial(N,p),     p=1/(8F)=(2−t)/[4(4−t)],
    t=(2−16p)/(1−4p).

The split of A+B is a fair binomial under symmetry. Profiling a separate λ gives the same shape likelihood. The generator directly draws the joint sufficient count law, without generating coordinates or pretending that each event pair is independent. The two cells are matched repeated experiments. A single sky map does not give these interventions.

At observed N the conditional Fisher information is N p′²/[p(1−p)], with p′=−1/[2(4−t)²]. Average over N by substituting λF. For each cell write l=t(0), r=t(V), w=t(P). Then h=H/P=l/(w−l), u=V/P=(r−l)/(w−l). For positive gains and pilot the three means identify h,u. Define C(a)=(a₊−a₋)/(a₊+a₋). The estimand is Δ=C(h+u)−C(u). Compute the local variance floor by contracting the gradient of Δ in all six t values against the diagonal inverse information, reserving the half pilots for checking. With equal λ, the synthetic offset example gives standard deviation ≥12.53052/√λ for regular locally unbiased estimates. This differs from the numerical trial, which varies the rates. Removing the pilot leaves the sign identifiable because Δ>0 exactly when l₊/r₊ > l₋/r₋, provided Vᵢ>0. The magnitude is then generally ambiguous.

## Confidence sets and tests

For every panel with N>0 take the observed half fraction plus or minus 2/floor(√N) and invert monotonically, clipping to t∈[0,1.6]. When N=0 retain the entire range. The conditional failure probability is ≤2 exp(−8) per panel by Hoeffding. All eight intervals cover together with probability ≥1−16 exp(−8)>.994 per design. No independence between panels is needed for this union. The fitted information formula assumes independent preparations. Evaluate the rational ratios on the corners since their denominators are positive and they are coordinatewise linear-fractional. Bound the centroid differences by interval subtraction. The main reader reports unresolved if positive visible and pilot increments cannot be certified. A half pilot inconsistent with (l+w)/2 rejects the model and invalidates the offset interpretation, even if the numerical interval excludes zero.

For the positive control Hᵢ=(1+i/10)/3, Vᵢ=2/3, P=1, g₋=.65 and g₊=.95. The true shift is 1/30. For the null use Hᵢ=1/3. Simply taking the on-state geometry centroid would give 3/16 on this null. Each panel's expected flat count is its baseline multiplied by a uniform factor between .75 and 1.25. The table shows one PCG64 synthetic realization per baseline with intervals rounded outwards.

| Baseline per panel | Offset interval | Sign by off/on alone | Lower endpoint exceeds .01 |
|---|---|---|---|
| 10⁴ | Unresolved | Unresolved | No |
| 10⁶ | [−.29458,.37444] | Unresolved | No |
| 10⁸ | [−.00193,.06953] | Positive | No |
| 10¹⁰ | [.02984,.03692] | Positive | Yes |
| 10¹² | [.03300,.03368] | Positive | Yes |

The null never excludes zero. The half-pilot check rejects a deliberate 5% departure in both cells from 10⁸ through 10¹². The last table column allows an **additive error in Δ** of .01. It gives no bound on a general coordinate misregistration. Each row uses observed counts rather than nominal precision at the generating parameters. The examples do not establish necessary sample sizes. In [counts.csv](counts.csv), doses 0,1,2,3 are off, on, full and half pilot. In [offset.log](offset.log) the final booleans are half-dose agreement and nominal registration margin, respectively.

## Adversarial sensitivity

1. **Bounded switch drift.** In the off/on experiment let each gain ratio gᵢ(0)/gᵢ(Vᵢ) lie in [1/L,L]. Co-centering implies that the physical off/on fractions are one common value f. Write ρᵢ=lᵢ/rᵢ. The smallest compatible L is √[max(ρ₊/ρ₋,ρ₋/ρ₊)] whenever the geometric mean of these positive ratios is below one. Necessity follows by division, and f=√(ρ₊ρ₋) attains it. Here the threshold is √(319/279)=1.06928442. At baseline 10¹⁰ the data imply [1.06643,1.07236]. A 1.05 cap excludes co-centering, whereas 1.07 is inconclusive. This uses the same simultaneous event, not an additional fit. The sharpness construction is for two doses alone.
2. **Unrestricted local response.** Set the co-centered hidden baseline to 1/3 and replace the gain by gᵢ(v)=gᵢ(Hᵢ+v)/(1/3+v). It is positive and smooth over the dose range. Every t and every geometry agrees even with continuous calibration. This rival has position-dependent response functions, not one universal rescaling of G.
3. **Positive conversion with constant local gains.** Set H*=11/30 and βᵢ=(H*−Hᵢ)/(Hᵢ+Vᵢ). Change the gain to gᵢ/(1+βᵢ) and the hidden stress to (1+βᵢ)Hᵢ+βᵢv. Every t is identical for every dose. The hidden on-state energy is H* in both cells, so its centroid now agrees with the visible centroid. β₋=2/29 and β₊=0. An auxiliary null beam with the same spatial profile supplies the difference. Excluding conversion or independently auditing absolute incident energy matters more than adding more doses. The full likelihood is identical and its information vanishes along a continuous version of the copy.
4. **Loss selected by order membership.** Take latent rates 1/.8 times larger and retain both half strata with probability .8. In a co-centered model with t₀=gᵢ(1/3+v), retain the remainder at .8[F(t)−1/8]/[F(t₀)−1/8]. The eight efficiencies span .78946 to .82832. The three Poisson means per panel match exactly. This attacks the selected counts only. It requires membership information, potentially unavailable to a past-only detector.

The counts are operational records. The matched impulse family, stress routing and positions ±1 are supplied. No absolute time, length or fundamental-metric exclusion follows. The Poisson reduction is analytic. Count inversions and the gain constructions use exact rational arithmetic. Four Z3 queries check scalar implications, while the information value and draws are numerical. Run `bash replay.sh` with the parent environment. The [sensitivity extension](drift-plan.md) followed inspection of the first synthetic rows.
