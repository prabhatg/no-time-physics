# Does one smearing scale fix the photon and a causal spinor?

**Certified counterexample.** In a two-mode continuum diamond there is a unique positive smoothing floor δ²=11/360 giving exactly opposite electric and magnetic phase curvatures of equal magnitude. The commutator stays unchanged. Even this exact static match cannot diagnose propagation.

**Numerical test.** With the inverse of the four-dimensional smeared operator, two of twelve cases pass at δ=.1 and none at either smaller floor. **Certified spin test.** The direct spinor extension contracts in two of sixteen cases. Neither preserves even constant spinors on interior rows. These are tests of the stated prescriptions only.

[Plan](plan.md) · [Exploratory extension](smooth.md) · [Proof guards](guard.py) · [Replay](replay.sh)

## A smooth phase on the shared orders

Use the four fixed 4D orders of LAW-0192, replicate zero, retaining the causal relations when rounding coordinates to seven decimals. If i precedes j with n events between them, take Bᵢⱼ to be ε times the mean saturated path phase times

    Fₙ = Σₖ₌₀³ wₖ binom(n,k) εᵏ (1−ε)ⁿ⁻ᵏ,      w = (1,−9,16,−8).

Other off-diagonal entries vanish and Bᵢᵢ=−1. This fixes field units by dividing out the usual dimensionful factor. Link angle is f(xᵢᵘxⱼᵛ−xᵢᵛxⱼᵘ)/2 in plane 01 or 12. Translating the origin is an endpoint gradient. The [path derivative](base.py) uses the supplied uncentered coordinates. Let

    G=B⁻¹, K=i(G−G†), H=G+G†, Y=√(K²+δ²I),
    W=(Y+K)/2, F=(Y−iH)/2, phase = Im log det F.

This is a deformation of the positive-part state. It changes occupation to smooth the null space. Gauge gradients conjugate B and hence the entire prescription. The Hermitian part bounds the smallest singular value of F below by δ/2. The phase assumes the same complex Gaussian normalization as LAW-0192. A field-dependent measure, an independent change of occupation or an added contact changes that assumption. In the control labeled shift 1 replace G by G+I only inside H. The commutator and W remain unchanged.

[Calculation](action.py) differentiates analytically before floating evaluation. If C contains the cover phases then (I−C)⁻¹ sums all saturated paths, normalized by its zero-field value on each related pair. Differentiate inverse matrices using G′=−GB′G and G″=−GB″G−2G′B′G. Solve the two Sylvester equations

    YY′+Y′Y=(K²)′,   YY″+Y″Y=(K²)″−2(Y′)²

in the zero-field eigenbasis of K². Take the imaginary part of Tr(F⁻¹F″−(F⁻¹F′)²). The [independent check](compare.py) instead builds finite-field matrices and sums minus arctangents of the eigenvalues of Y⁻¹ᐟ² H Y⁻¹ᐟ². It checks rephasing and extrapolated differences from steps .01 and .005 at N=128, δ=.03 for all three smeared cases.

| [Ordinary inverse](scan.txt), ε=.3,.1,.03 | Opposite signs | Also within 5% of unit magnitude ratio | Opposite signs after contact removal |
|---|---:|---:|---:|
|δ=.1|8/12|2/12|2/12|
|δ=.03|9/12|0/12|2/12|
|δ=.01|9/12|0/12|3/12|

At 1024 and ε=.03 the ratio is −4.9974 at δ=.01. Removing the contact gives equal signs. The two coarse passes are at 128, ε=.1 and 256, ε=.03. Neither survives decreasing the floor. ε=1 is retained separately as a local control. The [scan](scan.txt) reports a conditioning diagnostic, the larger of the negative eigenvalue correction and N times machine epsilon times the largest squared-mode eigenvalue, divided by δ². This is a warning scale only. At ε=1, N≥512 small eigenvalues become unreliable. Those rows are excluded from quantitative replay comparisons. The [scanner comparison](compare.log) uses only smeared cases for the gate.

## A perfect false positive

**Certified, exploratory.** Reuse LAW-0192's projection *before* forming the state, on the constant and centered time modes of the continuum unit diamond. This is a control with the massless straight-phase light-cone kernel. It does not assert convergence of B⁻¹ to that kernel. The [polynomial integral](cut.py) and [rational quadrature](cutcheck.py) are the two prior derivations, rerun here. With off-diagonal commutator magnitude √15 a and H diagonal entries b,c, their [moments](cut.log) give

| derivative | a | b | c |
|---|---:|---:|---:|
| value | 1/30 | 1/6 | 0 |
| 01 second | −1/4200 | −11/12600 | 1/5040 |
| 12 second | −1/12600 | −1/3150 | 1/5040 |

First derivatives vanish by reflection. Set d=δ² and y=√(15a²+d). The phase is −atan(b/y)−atan(c/y). For each x=b,c, the contribution to y times its second derivative is (15aa″x−y²x″)/(y²+x²). [Symbolic calculation](smooth.py) and [Z3](guard.py) give

    y Φ″₀₁ = (765d−16)/(25200(45d+2)),
    y Φ″₁₂ = (270d−23)/(50400(45d+2)).

At d=0 this reproduces 32/23 and two negative curvatures. The signs agree throughout 0≤δ≤.1. At d=11/360 the two values are nonzero, equal and opposite, with positive electric coefficient. The null speed and underlying commutator were held fixed throughout. Selecting this floor after the scan spends a free parameter. A photon would require a transverse dynamical pole and an independent physical state selection rule.

**Certified contact check.** Use a single four-event diamond, with holonomy exp(iθ) on the last edge of one arm. The direct bottom-to-top smeared term has two intervening events and uses the mean of the arm phases. For this check only take Y=(I+K²)/2, which dominates |K| eigenvalue by eigenvalue. [Matrix derivatives](diamond.py) and an independent [Laurent determinant](diamondcheck.py) agree that at ε=.1 the sign of the phase curvature flips from positive to negative on contact removal, while at .03 it remains positive. In a single-loop geometry the two field curvatures are a common number times the squares of two areas. Opposite signs are impossible there.

## Direct spinor lift

**Certified finite test.** On the transposed support, take D=I+L with

    Lⱼᵢ=−Bᵢⱼ (Δt I+Δx·σ)/(n·Δ),  i≺j,

with Pauli matrices, timelike unit normal n=(1,0,0,0) in the initial frame and Δ=xⱼ−xᵢ. Use all rows. Under the x boost let S=aI+bσₓ, a²−b²=1, a>0. Boost Δ and n with t′=(a²+b²)t+2abx and x′=2abt+(a²+b²)x. Then D′=SDS, the input spinor transforms by S⁻¹ and output by S. Input flux metric S² and output metric S⁻² give the same norms as initially. The 01 background is invariant under these boosts. This includes the five null-coordinate scales 1/9,1/4,1,4,9. [Lean](Flux.lean) rechecks the abstract product and CAR identities from LAW-0192 and [Z3](guard.py) tests the scalar reductions. The boost convention here chooses the opposite helicity sign to the previous example.

| Events | ε=1 | .3 | .1 | .03 |
|---:|---:|---:|---:|---:|
|128|>1|>1|>1|<.85|
|256|>1|>1|>1|<.85|
|512|>1|>1|>1|>1|
|1024|>1|>1|>1|>1|

Each inequality holds separately for zero field and 01 field 1.3. With R=D⁻¹, D(R+R†−I)D†=I−LL†. Thus a norm above one excludes positive CAR in this prescription. A strict contraction gives CAR lower bound (1−r)/(1+r) at norm bound r. Antichain compression gives the identity in the rest frame and its transported form after boosting. As in LAW-0192, strict contraction leaves flux missing between separate ordered antichains. A constant free solution on a row requires Σᵢ Bᵢⱼ=1 by tracing the Pauli matrices. [Exact row tests](spin.log) fail this necessary condition somewhere on the N/8 interior for every candidate. There is no affine Weyl approximation claim.

[Search](seek.py) proposes trial vectors. The [checker](verify.py) recomputes binomial weights and uses [integer path intervals](paths.py) with degree-32 Taylor remainders inherited from LAW-0192. The representative real and imaginary entries on a 10⁻⁷ grid enclose the true ones within two units. Frobenius error is below .001. For lower bounds it checks a gain exceeding 1.001 by integer multiplication. For upper bounds it verifies positivity of .849²I−LL† for the representative using integer Gram products and the [conservative Schur checker](schur.cpp). The checker subtracts one grid unit per remaining dimension at each rounding to bound the spectral loss. The earlier optimized affine witnesses are unaffected.

These probes share the order, path prescription and ε. Durations and lengths used for field planes, normal and spin direction remain supplied by the embedding. Neither sector selects ε or excludes a metric producing the same records. Run **bash replay.sh** from this directory in the parent environment.
