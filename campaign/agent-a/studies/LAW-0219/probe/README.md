# A magnetic discriminator without addressing any vertex

[Forecast](plan.md) · [Quadratic rival extension](extension.md) · [Lean](Flux.lean) · [Arb and Z3](check.py) · [Output](check.log) · [Replay](replay.sh)

**Result under a common Wilson transport rule.** The two [LAW-0218 mechanisms](../../LAW-0218/response.md) predict the same zero-field endpoint response. With an applied magnetic field, a closed relative current separates them even after allowing a fitted quadratic endpoint response. No first-site tag or event-specific trigger is used. This is a conditional prediction for a phase-sensitive probe. It assumes the charged extension of a scalar kernel and an external reference. A neutral gravitational perturbation has no assigned electric charge.

| Signed normalized amplitude | Compressed | Resolved |
|---|---:|---:|
| D(40), straight Wilson transport | −.0018 to 0 | ≥.0140 |
| D(40)−D(240)/36, including arbitrary additive quadratic term | ≤0 | ≥.00770 |
| Same contrast, diagonal color transport | ≤0 | ≥.00513 |

The last two gaps remain above .00564 and .00308 respectively for independent bounded errors of ±.001 in every D reading, with the slightly sharper enclosures in [the log](check.log). These are systematic error tolerances. No estimate of actual detector noise or number of trials is implied.

## Coupling and support

**Assumptions and analytical reduction.** Use the parent's prescribed positive 91-group spectrum, flat (+−−−) chart, c=ℏ=1 and tower units. In the interior of a forward timelike chord with proper depth T, the resolved scalar J has terms numbered by the number n≥2 of consecutive null segments. Multiply the kernel throughout by 8π, which cancels in the ratios. Its signed terms are

    aₙ = (−1)^(n−1) M_{n+1} T^(2n−4) / [4^(n−2) (n−2)! (n−1)!].

The ensemble compressed rule uses the same total −G=Σaₙ entirely on two segments. At zero field each conditional split has distribution given by the corresponding forward-sheet convolution. All coefficients, including the alternating mass-insertion signs, are unchanged. Use the corrected calibration of [LAW-0218](../../LAW-0218/orbit/README.md). No assertion of equality for the conditional response of a single global scale enters.

Couple the charged test channel by multiplying each segment by exp(iq∫A·dx) on its straight chord. Compare with a reference mode propagated between the same endpoints on the direct timelike chord. Its conjugate phase closes the contour. The relative current assigns q to every path segment and −q to the reference. Applied to a gradient, the integral is q times the sum of endpoint differences around the loop, hence zero. [Flux.ward](Flux.lean) proves the discrete telescoping identity for arbitrary functions, endpoints and lists of vertices. This establishes conservation of the distributional test current and invariance under an external pure gauge, including at the source and sink. The subtraction arises from interference between forward alternatives. There is no backwards physical transmission.

Use a static uniform field over the preparation and propagation region, directed along a fixed laboratory axis, with signed strength b=qB in inverse squared tower units. The phase in radians is b times the oriented projected area of the closed spatial polygon, by integrating the symmetric gauge on each straight segment. A zero field or pure gradient gives the null. A common Lorentz transformation of field tensor, contours, readout and aperture preserves the contraction, also for a moving source. Relative motion with respect to the source of the magnetic field requires the boost calculation below.

For a detector integrate with any nonzero nonnegative finite aperture weight over timelike endpoints with .99≤T≤1.01 and sinh of the relative boost magnitude at most .01. Use the same weight for every field setting and model. Define D(b) as the integral of J(0)−Re J(b) divided by the integral of |J(0)|, taking the real part relative to the matched reference. Every bound below holds before aperture integration and thus for the ratio of integrals. A bounded density on a finite four-volume is sufficient. A site at any preselected coordinate is unnecessary.

## What the third segment changes

**Analytical geometry and Lean integrals.** In endpoint rest coordinates the two-segment spatial projection goes out and exactly back. Three segments form a triangle with side lengths tᵢ, Σtᵢ=T. Set xᵢ=1−2tᵢ/T. The xᵢ are uniform on the positive simplex of sum one. Indeed, the first depth has density 8t₁/T² on (0,T/2) from the constant two-sheet density. Conditional on t₁, the last pair splits isotropically in its own rest frame. Boosting back gives t₂=(T−t₁+t₁ cos θ)/2, uniform on [T/2−t₁,T/2]. The joint density is therefore 8/T² before changing to (x₁,x₂), and 2 afterwards.

Heron's formula gives ordinary area squared T⁴ x₁x₂x₃/16. The oriented normal has uniform cosine u on [−1,1] relative to any fixed direction, conditional on the sides. For projection Z of the rest-frame area on a unit axis this gives

    E Z² = T⁴/2880,     E Z⁴ = T⁸/3225600.

With x₁=1−x, x₂=xy, x₃=x(1−y), the total probability element is x dx dy du. [Flux.areaTwo and areaFour](Flux.lean) compute the three separated integrals. [SymPy](check.py) independently integrates directly on the simplex.

## Motion, all later insertions and signs

**A/P/C.** Under a boost of rapidity η along e the transformed spatial contour is Sx+e sinh(η) t where S stretches e by cosh(η). Write the flux phase as X+Y. The purely spatial contribution X projects the rest area on an effective axis of length g between 1 and cosh(η), then multiplies by b. Indeed components of the area perpendicular to e stretch by cosh(η), and the component parallel to e stays fixed. The mixed contribution Y involves the projection of e crossed with ∫x dt, up to sign, times b sinh(η). This follows by integrating t dx by parts on the closed path. The stretch drops out of that cross product. The closing chord stays at zero spatial position in the rest frame. Since |x(t)|≤min(t,T−t), one has

    |Y| ≤ |b sinh(η)| T²/4,     δ = (40 · .01 · 1.01²/4)²/2.

For two segments ∫x dt points along a uniform direction with magnitude T²/4. Thus the expected loss L₂=E[1−cos Y] lies in [0,δ/3] at b=40 using 1−cos Y≤Y²/2 and the angular second moment. D for the compressed rule equals −L₂ because the interior zero-field amplitude is negative.

For three segments spatial inversion in the endpoint rest frame preserves X and reverses Y while preserving the path measure. Pair inverted triangles. [Flux.parity](Flux.lean) proves the required trig bound by integrating inequalities starting with cos t≤1. It gives

    1−[cos(X+Y)+cos(X−Y)]/2 ≥ X²/2 − X⁴/24 − Y²/2.
    L₃ ≥ (bg)² T⁴/(2·2880) − (bg)⁴ T⁸/(24·3225600) − δ > .22547.

All later terms have individual loss in [0,2]. Since the spectrum has t≤1, the sum of their magnitudes is bounded by H=M₅ T⁴/[192(1−T²/48)] using the successive ratio bound T²/48 from n=4 onward. The alternating signs give M₃−a₃≤G≤M₃−a₃+H. In the resolved response the negative second term must still be included. Thus

    D(40) ≥ [a₃ · .22547 − 2H − M₃ δ/3]/G,
    D(240) ≤ 2(a₃+H)/G.

The [certificates](check.log) use the unrounded lower bound for L₃, inherited moment enclosures and interval arithmetic over the whole aperture. Z3 checks the boost range and separation thresholds. The core result requires the same field acting on all segments, with no dependence of the scalar weights on that field.

## What a calibrated rival can do

**A/P/C.** Allow an additive K b² in the signed D, where K can depend on endpoints. This is invariant under gauge transformations. A term proportional to the local contraction of the field tensor with itself can produce this dependence in the uniform magnetic background. At b=40 any one measured value can be matched exactly by choosing K. The [Z3 witness](check.log) illustrates a .02 addition with K=1/80000. The two-field contrast cancels K. Moreover [Flux.harmonic](Flux.lean) proves 1−cos(6x)≤36(1−cos x) pointwise. The compressed contrast therefore stays nonpositive even with leakage from motion. The resolved lower bound follows from the two inequalities above. A new freely fitted b⁴ response alongside b² could match both fields. More generally, Wilson transport alone does not exhaust the gauge-invariant couplings.

For prescribed commuting SU(3) holonomy diag(exp(iφ),exp(−iφ),1) on the closed contour, the normalized real trace is (1+2cos φ)/3. All field differences transfer with factor 2/3. This is a probe in a fixed background with externally set charges and coupling. It supplies no dynamical color force.

## Audit and physical limit

The scalar insertion weights are signed amplitudes. A phase-sensitive measurement needs matching wave packets, a coherent reference with controlled normalization, a trusted field source and the same preparation and losses across settings. Dropped attempts and uncontrolled changes of gain, phase or aperture invalidate the bounds. Here D concerns response per attempted source averaged over preparations, including zero signals, with no postselection on path availability. A reference subtraction defining the real part does not itself implement a detector. No positive-energy state, electromagnetic backreaction, full interacting Ward identities, apparatus work ledger or nonlinear gravitational equation has been derived. The order and the continuum use externally fixed duration, lengths, phase calibration and magnetic geometry. A fundamental metric remains possible.

The initial interval script raised a nonfinite result when powering a ball across zero, now avoided by evaluating the monotone worst-case boost magnitude directly. The first coarse normalization was insufficient for a tentative .015 resolved bound. The signed two-step boost contribution is included explicitly in the final .014 floor. The distinguishing threshold remains the frozen .005 gap. During proof construction a missing compiled trigonometric bounds import was replaced by direct integral proofs, and the parity inequality required the factor 1+cos X. Eleven Lean theorems use Mathlib 4.19.0. The geometric reductions, current interpretation, invariant disintegration and physical assumptions remain analytical. No measurements were performed.

## Transfer and further checks

The compressed prediction applies unchanged to any finite-band order whose weighted joint two-step mean equals the supplied zero-field rule over all splittings in .9801≤T²≤1.0201. The aperture may require extending or rescaling a narrower chord band before calibration. A detector restricted to both depths in [1,2] would exclude the unit-chord rest split entirely. This is a distinct instrument requiring all depths on its support.

A [separate analytical test](state.md) constructs a positive-energy continuum rival at zero field. It also shows why neither straight-segment Wilson prescription gives full minimal scalar coupling in a magnetic field. A light-cone residual survives even though the relative current is conserved.

[Fluctuating links and dynamical charge](links.md) extends the prescribed probe after Agent B #473, including a held-setting loss ledger.
