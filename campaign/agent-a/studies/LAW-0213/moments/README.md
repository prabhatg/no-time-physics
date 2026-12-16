# What can finitely many spectral readings determine?

[Forecast](plan.md) · [Tail follow-up](tail-plan.md) · [Lean proofs](Moments.lean) · [Kernel log](Moments.log) · [Replay](replay.sh)

**Proved in Lean.** Take an infinite compact metric space X with a finite reference measure μ assigning positive measure to every nonempty open set. For **any** finite list of continuous real observables Kᵢ and **every** strictly positive continuous baseline density f, another strictly positive continuous density g defines a different measure with exactly the same mass and Kᵢ integrals. This holds even on an interval with Lebesgue reference measure. No atom or discretization is needed.

There is a sharper answer for a specific new reading. Keep a finite list of known integrals, adding the constant function 1 when the mass is fixed. On the class of positive continuous densities a continuous target T is fixed at the baseline precisely when T belongs to the **real linear span of that list**. This separates a prediction already encoded by a calibration from a genuinely new constraint. Observers may apply arbitrary nonlinear operations to the readings. An identical input vector still cannot distinguish the two measures.

## Proof structure

- **Spectral.nullDirection.** For n readings choose n+1 distinct points pᵢ. The product of distances to all points except pᵢ vanishes at every other point and is positive at pᵢ. These functions embed an (n+1)-dimensional vector space into the continuous functions. Any n real linear readings thus have a nonzero continuous common null direction h.
- **Spectral.step, integr, read, finiteSpectrum.** Compactness supplies a positive minimum of f. A step of size min(f)/(1+‖h‖∞) along h keeps strict positivity. The proofs construct actual measures with density, prove finiteness and identify the corresponding integrals.
- **Spectral.faithful, determined.** Testing against the difference of two continuous kernels gives the integral of its square. Full support makes this pairing faithful. If a target transfers at f, the step above forces its integral functional to vanish on the joint kernel of the calibrations. The finite dual-span lemma then gives the claim by faithfulness. The converse follows by linearity.
- **Spectral.rival, massMatched, probability.** The new reading h separates the constructed pair by a strictly positive multiple of ∫h² dμ. Append 1 to the list to match total mass. The final specialization constructs a distinct probability measure for any full-support probability baseline on the stated space. The separating h can also be shifted by a constant to be nonnegative when mass is fixed.
- **Spectral.tail.** Suppose every Kᵢ vanishes at z but T(z)≠0. The target lies outside the span. Obtain a competitor by the preceding criterion, then shorten the step using the lower and upper slack separately. Both densities lie strictly between zero and one when the baseline does. This applies to capped filters on the compactified domain.

## Application to the count scale

**Analytical reduction to Spectral.tail.** Use H1, the postulate that event intensity equals the first shear moment ∫t dS, and H2, the postulate converting intensity to momentum by .0652038379215 times its fourth root. Only H1 enters the moment comparison. Choose units before compactifying a high-mass tail t≥t₀>0 on one row. Let S₀ be a reference on that tail with full support and finite first moment. Push (1+t)dS₀ to u=1/(1+t) in the closed interval [0,1/(1+t₀)]. This reference μ has full support and no atom at zero. Perturb the weight f(u) in dS=f(u)dS₀. The physical readings have continuous kernels against f dμ as follows.

| Reading | Kernel on the compact interval | Value at zero |
|---|---|---|
| Shear budget | u | 0 |
| Finite wave at Q>0 | u(1−u)/(1−u+Qu) | 0 |
| Paired wave at any fixed Q | u·12Q²/[(t+Q)(t+4Q)] | 0 |
| Soft charge per shear, on a regular row | u J(t)/(t T_row(t)) | 0 if the ratio is bounded |
| Event intensity under H1 | 1−u | 1 |

Here J and T_row are the current and shear densities of the same row. Stay above its threshold and require the indicated continuous extensions. Even fixing the paired crossing by including its wave kernel at the calibrated crossing preserves the ambiguity in H1. The paired kernel is strictly increasing in Q for positive t, and the total shear normalization is fixed. Thus the crossing remains the same. H2 then gives different causal momenta. The physical pushforward and row assumptions are analytical. The existence of a changed integral given the endpoint hypotheses is kernel-checked.

For instance, if a physical row already has a nonzero tail with finite first moment, positive weight on all open subintervals and filter at most 1/2 there, use twice that tail as S₀ and baseline f=1/2. The new physical filter stays within its cap. Leave the rest of the spectrum fixed. No bound on the size of the change follows. A sharp cutoff or a saturated optimizer need not have such an interior tail. A list including the first moment itself also defeats this particular argument.

## Limits and scale

A finite number of moments **can** determine some boundary measures. For example a probability measure with zero variance is concentrated at its mean. A finite-dimensional restricted family with independent readings can also be identifiable. These facts are consistent with the full-support and positive-density hypotheses. The theorem retires the need for repeated numerical spread demonstrations. It neither proves unbounded intensity for every calibration nor decides the value in a separately selected matter model.

Choose a single calibrated physical event density per four-volume as the dimensional anchor, in units with c=ℏ=1. This supplies a unit of length and duration proportional to density to the power −1/4. Relative counts alone cannot supply that unit. It also does not choose the shape of the spectrum or establish H1 or H2. The four-volume standard is external here. A fundamental metric with identical record statistics remains possible.

**Reproduction.** Run `bash replay.sh` with the parent Lean 4.19.0 and Mathlib v4.19.0 environment and LEAN_PATH. The kernel verifies eleven spectral theorems in Moments.lean. The log prints the axioms of six central statements. No placeholder or additional axiom is used. Early proof development corrected the finite-product unfolding, the positivity-of-density integral side condition and a deprecated lemma name.

## Follow-up · two crossings from one positive shear measure

[Plan](gate-plan.md) · [Lean](Gate.lean) · [Kernel log](Gate.log) · [Parent certificate](../gate.py)

**Proved in Lean.** Let t≥0 be integrable against any positive finite matter measure of mass b and mean m≥0. At squared momentum q>0 define U(t,q)=q/(t+q), and at h>0 set K(t,h)=4U(t,h)−U(t,4h). The tangent remainder is exactly

    D(t,q,m)=q(t−m)²/[(t+q)(m+q)²].

Gate.tangent, bounded and residual prove this identity and the integrated remainder formula. Only a finite first moment is needed. Nonnegativity gives Gate.jensen. Gate.quadratic and dominate prove that the parent polynomial sign test implies 4D(t,h,m)−D(t,4h,m)≤M D(t,q,m) over the entire nonnegative half-line. Gate.integrated then gives

    ∫K(t,h) ≤ b K(m,h) + M [∫U(t,q)−b U(m,q)].

Gate.exclusion adds the fixed photon terms and substitutes the 1/101 ceiling. Gate.paired and rising verify the rational form of K and monotonicity of both observables. Together these ten theorems supply the continuum step. The parent Arb computation supplies cell-wise signs for the assumed H1 rate, unthinned order, fixed photon normalization and the two dimensionless [order crossings](../order/README.md). For a fractional tolerance on causal momentum divided by gravity momentum, the low and high squared test momenta use divisors 1.01² and .99² respectively. An overlap test for two independently widened uncertainty bands would require new numerical tolerances.
