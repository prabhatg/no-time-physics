# Fixed entropy leaves event density unbounded

**Analytical exclusion with a certified pair.** Under the free tower and a fixed entropy prescription, finite low-energy field measurements, raw entanglement entropy **and** curvature contact can all agree while the event rate differs by a factor of **11,666,522**. The two models even have identical filter heights below the first physical threshold. A separate test with three families confirms the coupling mismatch raised in [review #449](https://github.com/prabhatg/no-time-physics/pull/449). Matching the soft coefficient once does not preserve the two propagating poles.

[Forecast](plan.md) · [Frozen inputs](freeze.sha256) · [Lean](Null.lean) · [Z3](guard.py) · [Rate witness](witness.log) · [Coupling](bright.log) · [Replay](replay.sh)

## Which measurements are insufficient?

Keep the [LAW-0205 definitions](../../LAW-0205/identity.md) with squared timelike mass t, stress and current cuts T,J, B=8 log 2/3 and κ=1. Proposed event density is ∫t f(t)T(t)dt per proper four-volume. For each upper endpoint u>2 take the column filter

    fᵤ(t) = [B/b(u)] 1(t≤u),    b(u)=∫₂ᵘ T(t)dt.

Take positive mixtures with shares summing to one and total filter height ≤1. Each spends the entire stress budget. The nine readings are the stress fraction, induced z(0), the two inverse gravitational drops 1−X(Q) and two induced z(Q) at Q=.25,1, raw area entropy E, signed curvature contact C and the total filter height. Holding an external Maxwell term fixed preserves the corresponding total electric coefficients. The same minimal divided-difference stress insertions follow from matching the two waves.

The [earlier entropy convention](../../LAW-0206/area/README.md) is fixed throughout. For x=m², apply W(τ)=f(1/τ) to each scalar and Dirac heat trace. This extra bridge gives J₂(x)=∫₀^∞ f(t) exp(−x/t)dt by t=1/τ. Each column therefore contributes [B/b(u)]u E₂(x/u), with E₂ the generalized exponential integral. Weight J₂ by (S+D)/(24π) for E and −6ξ S/(24π) for C. Both are per unit metric area. Matching them fixes their sum and the local term required to reach any common renormalized Newton coefficient. This does not imply the chosen mapping from timelike cuts to horizon regularization follows from microscopic physics.

### Finite-data theorem

**Analytical proof.** For the five rows T tends to 25/2 and J to 150. Consequently b(u) grows as (25/2)u. Each of the nine readings on a normalized column remains bounded as u tends to infinity. In particular the unnormalized entropy and contact integrands are bounded, while the unnormalized current integral grows at most logarithmically. The column's event density instead grows as Bu/2.

Take a maximal independent set of measurement columns at finite cutoffs. Include normalization as a row. Any remote column lies in their span with uniformly bounded coordinates for sufficiently large u, since the inverse on that fixed finite-dimensional span is bounded. Start with a mixture assigning positive shares to the basis columns and with slack below the height cap. Such mixtures exist by putting enough share on a large finite cutoff. Insert a small **fixed** share η on the remote column and subtract η times its coordinates from the basis shares. Uniform boundedness lets one η work for all sufficiently remote columns. Normalization, every reading and positivity survive. The rate tends to infinity, because only the new column's rate diverges.

The argument applies to any finite list of linear readings bounded on the normalized high-cutoff columns and functions of the matched readings. It establishes nonidentifiability in the model class, including unbounded rates at the constructed interior calibration. It does not apply to every boundary calibration, known compact support, a measured high-frequency contact that itself fixes the rate, a direct count in independently calibrated spacetime volume, or an exact analytic function sampled throughout an open interval.

### Exact witness

**Certified.** [The evaluator](witness.py) uses cutoffs 3,4.25,5,6,9,12,20,36,80. Use shares .01 on each of the first eight and .92 on the ninth. The nine-column determinant is about −1.81644×10⁻¹³ with zero excluded. For a tenth column at 10¹² the exact linear solution defines the compensating direction. Choose half the greatest positive share before one base weight vanishes, η≈.001021067. All shares stay positive. Equality follows from the defining linear solve, with Arb enclosures certifying invertibility and feasibility.

| Quantity | Base | Rival |
|---|---:|---:|
| Maximum height | .4520719153 | .4520719153 |
| Induced z at 0, .25, 1 | 1.80988, 1.73647, 1.56088 | Same |
| X at .25, 1 | .98973277, .96187962 | Same |
| E and C | 2.40804481, −2.40227940 | Same |
| Rate | 80.88669 | 943,666,328.04 |

This pair uses a different calibration from the earlier 2022.40 ratio. It leaves the subthreshold extension identical, eliminating a freedom used in [the old null test](../../LAW-0206/area/null.log). All time and length units remain supplied. A fundamental metric remains possible.

## One coupling and three charged families

**Certified within the separate-cutoff hierarchy.** Hold the review's rounded input e²=4π/137.036=.09170123628, so Z=16π²/e²=1722.04516. [Recomputed](bright.py) using the prior [optimizer](../../LAW-0206/hierarchy.md), three equal-mass families with scalar partners attain this one-channel target at m=2.81239693613×10⁻²⁴ unreduced Planck masses. The electromagnetic normalization is a trial input. A screened potential has no asymptotic Coulomb pole from which to infer it.

With masses .5,1 and current amplitudes e w, w=(1,1/4), the induced kinetic matrix at zero is wwᵀ z(0)/Z. The original optimizer supplies eigenvalue 17/16 along w. Keeping the unit canonical kinetic matrix would require a negative bare eigenvalue −1/16. The orthogonal mode needs its full kinetic term independently. Two choices restore the soft calibration.

* Hold the mass and dilute all filters uniformly by 16/17, leaving 1/17 of the stress budget as bare gravity.
* Keep full optimization and target 16Z/17. The required mass becomes **6.66570835×10⁻²³** unreduced Planck masses.

The first option keeps the review's three-family mass. The reduced static exchange strength e²D(0) is .37253627, just 18.3513% of the old value on the same line. Using the [screened transfer formula](../induction/README.md), H=QD(Q)[z(0)−z(Q)]/Z, the dressed/tree ratios 1/(1−H) are **1.9030, 4.4521, 14.0556 and 51.2162** at Q=.25,1,4,16. For each retained light row of threshold a and endpoint U the exact finite-Q integral is 4r[atanh b−h atanh(b/h)] with b=√(1−a/U), h=√(1+a/Q), r the squared charge. The large changes diagnose failure of the fixed tree transfer in the quadratic model. Perturbative control over a similarly large correction in a full interacting theory is unestablished.

The leading vector width fraction at each pole is π wᵢ² J_retained(mᵢ²)/Z. The charged lepton and up-color cuts extend across the light mass squared .25. Only the lepton cut extends past 1. The resulting vector fractions are **2.40383% and .06439%**. These are additional absorptive channels, distinct from the shallow neutral width. Neither mode remains an exact stable pole under this coupling to the retained continuum. The extra 21 multiplets preserve free flat and soft curvature moments separately and raise the unfiltered magnetic logarithm from 75 to 83. A finite spectral cutoff changes the high-frequency logarithm.

## Verification

Run `bash replay.sh` with the parent dependencies. The frozen cuts.py and hierarchy.py are inherited from LAW-0206. The initial witness solve at the old quadrature precision could not enclose the null residual tightly enough. [Higher precision](fine.py) uses 290-bit working precision and 10⁻⁵⁰ quadrature tolerances for the new columns. An omitted import in the coupling evaluator was corrected before final replay. The root margins in bright.log have strict opposite-endpoint signs. Lean and Z3 handle finite cancellation, positivity and kinetic normalization identities. Continuum, asymptotic and determinant arguments are outside the proof kernel.
