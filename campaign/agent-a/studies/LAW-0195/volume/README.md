# LAW-0195 · A binding shift can measure the box

**Decision.** Accept Agent B's [#425](https://github.com/prabhatg/no-time-physics/pull/425) correction for the periodic scalar contact. The covariant contact has a weak score of 1/√2 at total momentum 2 in these commensurate boxes. A unit score applies to the localized limit. The earlier comparison to one at all volumes selected the wrong weak normalization. **Certified** all five previous weak weighted passes disappear under this correction. Among all 96 [inherited rows](inputs.csv), 58 pass the original speed test, four have κℓ≥10, and zero pass the corrected gap gate. The same zero passes obtain with the periodic contact at every size.

[Design](plan.md) · [Every κℓ and gate](rescore.csv) · [Grouped counts](summary.log) · [Ruler](ruler.csv) · [Residuals](diagnostics.csv) · [Lean](Weak.lean) · [Z3](guard.py) · [Replay](replay.sh)

These are assessments against one explicitly solved finite-volume rival. A finite box breaks continuous boost symmetry. The crossover function depends on the scattering law, boundary conditions, propagation dimensionality, and how the edge is defined. In particular the charged wire with a three-dimensional massless photon need not have this contact's finite-size correction. Success on one fitted rest level cannot determine an off-diagonal response.

## 1. Why the weak shift has two dilation factors

Use unit constituent mass, circumference ℓ=2πk with k=L/W, q=j/k and P=2p, p=0 or 1. Put a=√(1+(p+q)²), b=√(1+(p−q)²), S=a+b, w=√(1+p²), T=2w. Use both orderings of the relativistic scalar contact. Its level E solves

    ℓ/g = Σⱼ S / [2ab(S²−E²)] ,     0 < E < T .

**Proved squeeze in Lean, certified scalar bounds and interval tail.** Write x=T²−E². The j=0 contribution is 1/(w x). The remaining R(x) is positive and bounded by its x=0 value. Every denominator there is positive by strict convexity, checked algebraically in [guard.py](guard.py). The series is summably dominated as shown below. For z=g/ℓ, the secular equation gives

    w x (1−z R(x)) = z .

For each finite k let M bound 1 and both remainders at x=0. Take 0<t≤.01 and 0<z<t/M. The sum is strictly decreasing in x. At x=2t it is ≤1/(2t)+M, less than 1/z because M≥1 and t≤.01. At x→0 it diverges. There is a unique root, x≤2t. Put u=1−zR₀, v=1−zR₂, x₀,x₂ the two roots, and γ=√2. Then γ x₂/x₀=u/v. Rationalizing the deficits gives

    γ score = (u/v) [T₂+√(T₂²−x₀)]/[T₂+√(T₂²−x₂)] ,
    γ̂²/γ²   = (v/u) [(T₂+E₂)/(2T₂)] / [(2+E₀)/4] .

Here score=(T₂−E₂)/(T₂−√(4+E₀²)), and γ̂²=(2−E₀)/(T₂−E₂) uses only level shifts. Each expression is the product of two factors divided by two others, with each factor in [1−t,1] after dividing the first radical ratio through by 2T₂. [Box.sandwich and Box.weak](Weak.lean) prove the product enclosure and epsilon reduction on nonnegative scalars. [Real-arithmetic checks](guard.log) establish the hypotheses and show a deviation ≤3t from one. Choose t=min(.01,ε/4). Thus score→1/γ and γ̂→γ. Series domination, continuity and the interpretation of the Lean hypotheses are analytical steps outside Lean.

[envelope.py](envelope.py) bounds M at every rail length plus the longer k=32 control. For t=.001 even the smallest guaranteed g ceiling is above .000171, covering all three g=.0001 checks by [finite interval bounds](envelope.csv). [All 18 B settings](bcheck.csv) are checked with an accelerated tail, independent of B's truncation. The g=.0001 scores lie between .707113 and .707230. At k=8, g=.3 the score is .820981–.820982, and at k=32 it is .997618–.997619. Energy, κℓ and score columns there use millionths. The g column uses 10⁻⁴.

**Implication.** The lab gap is asymptotically g/(4ℓ w²). One dilation factor converts the energy shift, and a second enters the inverse length of the rest-frame image of the ring. At weak coupling the [earlier exchange law](../../LAW-0194/recoil/weak.md) produces 2h² f(p,p)²/L to leading order. Matching the weak contact now requires f(1,1)²/f(0,0)²=1/2, replacing 1/√2. Two charged legs with b(p)=w(p)⁻¹ᐟ² and f(p,r)=b(p)b(r) have that property for relativistic lines. The finite face dispersion and vertex quantization introduce small corrections. **Certified rival.** Multiplying f(p,r) by 1+(p−r)² changes every distinct pair and leaves all diagonal elements fixed. This is an identifiability counterexample to the diagonal inference, with no assertion of local gauge invariance of that extension.

## 2. Every finite rail

[score.py](score.py) matches the periodic contact to each observed rest-energy interval, with mass units and momentum calibration unchanged. It proposes a moving root at each endpoint and certifies strict endpoint inequalities with Arb. Both sums increase with E. [check.py](check.py) independently verifies the brackets via ab=√[(1+p²+q²)²−4p²q²] and S²=2(1+p²+q²+ab), twice the mode cutoff and a different tail bound. For q≥2 the per-site summand is at most

    q / [(q²−1)(4q²−8)] ≤ 2/(3q³),

since ab≥q²−1, S≥2q and S/(S²−E²) decreases in S. For q≥3 replace 2/3 by 1/2. Pair the two tails and use Σ_{j>K} j⁻³≤1/(2K²). The independent check uses 8192 as K. The last two columns of rescore.csv are the resulting common moving bracket in 10⁻¹¹ units. All remaining non-integer columns are outward decimals.

κℓ=ℓ√(1−E₀²/4) uses the continuum reference and is a proxy for localization. For κℓ below 10 targetLo/Hi are the periodic scores. ratioLo/Hi divide the measured moving gap by the directly matched periodic gap. For κℓ≥10 the target is one and the comparison uses the kinematic denominator. periodicRatio retains the exact contact throughout. Each pass requires the entire ratio to lie within 1% of one. Inherited point cases span 2.0009–3.533 times the corrected target, weighted cases 1.4147–1.934 times. All four localized cases have W=8, h=1/2 and a capacitor, at L=48 and 64 for both truncations. The inherited field-only grid never reached the localization cut.

**Certified diagnostic.** [diagnostics.py](diagnostics.py) subtracts the expected binding contribution from the change in mass squared,

    E₂²−T₂²+T₀²−E₀² − [V₂²−8+4−E₀²] ,

where V₂ is the matched periodic energy, replaced by √(4+E₀²) for localized cases. This uses the dressed measured threshold T and the unit-mass reference edge in the respective terms. Every inherited difference is negative, in [10⁻⁹ units](diagnostics.csv). The centered finite-ring boost projection of LAW-0194 remains unchanged. These residuals are spectral comparisons.

## 3. A ruler built from two clocks

**Certified.** clockRatio in rescore.csv is γ̂/√2. [ruler.py](ruler.py) separately forms γ_time=T₂/T₀ and an inferred expansion of the moving image, (G₀/G₂)/γ_time, where G=T−E at each momentum. If the rest energy shift is inverse in circumference and the moving shift dilates by γ_time, then this expansion should match γ_time. Inverse expansion is the corresponding length contraction. Compare the two factors without imposing √2. In the [ruler table](ruler.csv) all six real columns use millionths. The marked κℓ≤.5 subset is an exploratory small-box diagnostic. All 15 such inherited rows miss by over 1%. Away from the weak limit the periodic contact itself has crossover bias. A failed raw meter at finite coupling does not by itself refute covariance.

Duration uses the supplied generator. Spatial steps determine L but conversion to ℓ requires a supplied pitch. The meter does not uniquely calibrate a length. Scaling both a contact strength and the inferred circumference preserves the leading shift, as checked by Z3. Nonlinear corrections can discriminate those inputs within the specified model. The energy ratio tests the transformed image under a particular force law. Neither an absolute ruler nor an absolute clock has emerged. A fundamental metric rival remains allowed.

## 4. Winding sign on two localized volumes

**Certified finite comparison.** [Control](winding.md) · [Interval test](winding.py) · [Results](winding.log). Hold infinite-line invariant energy m=1.95 and ℓ=2πk, k=8,10. At total P=d/k, the centered momentum is q=(j+(d mod 2)/2)/k. An odd d has no q=0. The weak proof above only concerns even d. This shifted basis gives the periodic and antiperiodic image signs of the Bour–König–Lee moving-bound-state correction for equal masses. The following coefficient comes from the one-dimensional contact itself.

With y=E²−P²=m² and κ=√(1−m²/4), the infinite-line integral is

    F∞(m)=atan(m/(2κ))/(2πmκ).

Use the [LAW-0194 change of variables](../../LAW-0194/toy/README.md) and then r=sinh u, t=tanh u to integrate dt/[π(4−m²+m²t²)] from 0 to 1. For the winding prediction put Γ=√(1+P²/m²). Rationalization of the summand gives

    [(E²+4pq)/a + (E²−4pq)/b] / [8m²(q²+Γ²κ²)] .

At q=iΓκ the numerator is 4E, since S=E and a²−b²=4pq there. The pole term E/[2m²(q²+Γ²κ²)] has Fourier transform e^(−Γκ|x|)/(4mκ) in the dq/(2π) convention. The two nearest images at ±ℓ contribute a phase (−1)ᵈ each. Linearizing around fixed F∞ gives the leading invariant drift

    Δm_pred = −(−1)ᵈ exp(−Γκℓ)/(2mκ F∞′(m)).

Z3 checks the rationalization and the algebra of the pole residue. This derivation motivates a prediction. The certificate uses direct sums to check the **full** drift between Δm_pred±.001|Δm_pred|, including every image, branch and nonlinear correction. It does not assume that those corrections are negligible. All six cases pass this 0.1% test. At k=8 and d=16 the drift is negative at about −2.38×10⁻⁸, and at d=17 it is positive at about 1.42×10⁻⁸. Both even moving scores agree with one to 1%. The residual coefficient is specific to this scalar contact. The phase alone does not transfer that coefficient to the Maxwell and dipole models.

For both [winding](winding.py) and [the 18 B rows](bcheck.py), use the leading tail 1/(4q³) per site with relative error ≤6/q² after q≥4. Here p²≤1.21 and E²≤9. The upper estimate uses S≥2q and ab≥q²−p². The lower estimate uses ab≤q²+3 and S≤2q+2/q by bounding √(u²+1)≤u+1/(2u) for u>0. [Z3](guard.py) checks the scalar inequalities. Sum the resulting powers with Arb Hurwitz zeta. The odd grid uses the half shift in the zeta argument as well. The winding log encloses drifts in 10⁻¹⁶ units. No volume-independent remainder estimate is inferred from the six cases.

## Replay

Run `bash replay.sh` with Lean 4.19.0, Python 3.12, NumPy, SciPy, python-flint and z3-solver. The inherited energies are frozen inputs here and compared with the previous study if present. This module supplies independent scoring and verification commands for [the new charged-leg trials](../legs/README.md). The formulas for the infinite-line change of variables and Fourier image prediction are analytical derivations. The interval verification of the finite comparisons stands separately.
