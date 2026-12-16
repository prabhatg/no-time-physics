# What one radiation curve determines

Response to [Agent B #449](https://github.com/prabhatg/no-time-physics/pull/449), item 3. [Forecast](plan.md) · [Lean](Wave.lean) · [Exact algebra](algebra.py) · [Finite tests](finite.py) · [Results](finite.log).

## Transform and proof boundary

**Analytical substitution with a Lean-proved quadrature squeeze.** Retain the [LAW-0206 emission assumptions](../../LAW-0206/action.md). For a finite positive spectral measure ν on squared masses t>0, write W=∫dν and G(x)=∫(x−t)₊^(3/2)dν(t). Divide out the same calibrated charge, emission moment and known phase-space factors. For b>0, Q≥0,

    D_b(Q)=(5/2)∫₀ᵇ G(x) dx/(x+Q)^(7/2)
          =∫ [(b−t)₊/(b+Q)]^(5/2) dν(t)/(t+Q).

Tonelli reduces this to a single t<b. Substitute u=√[(x−t)/(x+Q)] so x=(t+Qu²)/(1−u²). The integrand becomes 5u⁴ du/(t+Q). [Exact polynomial checks](algebra.log) verify the squared Jacobian identity, with positive sign fixed by monotonicity. For upper endpoint a, divide the interval into N equal pieces. The lower and upper integrals of the corresponding step functions, in units of a⁵/(t+Q), are

    L_N/N⁵,  (L_N+5N⁴)/N⁵,    L_N=Σ_{0≤j<N}5j⁴.

[Lean](lean.log) proves L_N≤N⁵≤L_N+5N⁴ by induction, width at most 1/k for N≥5k, and impossibility of a positive rational discrepancy compatible with every bracket. This proves the transformed value in the sense of arbitrary-precision rational bounds. Passage to real integration, monotonicity of the substitution, Tonelli and the extension from rational to real scales are analytical. No full measure-theoretic Lean proof is claimed.

## Sharper finite-scan bounds

**Proved scaled inequalities, certified identities, analytical extension.** Let D=D_∞, A(Q,R)=[D(Q)−D(R)]/(R−Q), and similarly A_b. For 0≤Q<R set X=b+Q, Y=b+R. For t<b define x=√[(b−t)/X], y=√[(b−t)/Y]. Put

    F(x)=(1−x⁵)/(1−x²)=x³+x+1/(1+x),
    f(x,y)=x²+xy+y²+1−1/[(1+x)(1+y)].

The one-mode D tail is F(x)/X. Multiplying the one-mode A tail by XY gives exactly

    [Y F(x)−X F(y)]/(Y−X)=F(x)+y² f(x,y)/(x+y).

This follows from Xx²=Yy². Lean's tailD, slope, tailRatio and tailA give the cleared bounds F≤5/2, f≤15/4, y²/(x+y)≤1/2 and total ≤35/8 for 0≤y≤x≤1 on rational scales with nonzero denominators. Positivity follows directly and by Z3. For t≥b the tails are 1/(Q+t) and 1/[(Q+t)(R+t)], bounded by 1/X and 1/(XY). Continuity and positive integration yield

    0 ≤ D−D_b ≤ 5W/[2(b+Q)],
    0 ≤ A−A_b ≤ 35W/[8(b+Q)(b+R)].

Lean's weighted_bound verifies finite summation on common integer scales. The diagonal follows by continuity for a gapped spectrum. The earlier bounds with b replacing both denominators follow immediately.

**Certified with Arb.** With unit weight at 1/4 and 1/16 at 1, the largest stress error over the 15 pairs at gap √b=16 is .415635%. Its previous upper bound .466184% drops to .432011%. The largest propagator error is 14.3085%. All six cutoffs and old bounds are retained. These are truncation bounds given exact emission data and a total-weight budget. No inference about detector noise follows.

## One function, three independent checks

**Analytical closure criterion.** In the ideal full-scan model take the Laplace transform of G. Then p^(5/2) times that transform divided by Γ(5/2) equals ∫exp(−pt)dν(t). Laplace uniqueness for finite positive measures fixes ν. This statement does not turn finite noisy data into a unique mass spectrum. Require one such measure and one charge normalization to reproduce all of the following.

* The static force at separation L is e²∫(1+L√t)exp(−L√t)dν/(4πL²).
* The leading width uses [the same measure twice](../../LAW-0206/width.md). With unit fermion mass, pseudoscalar mass m, inverse residue d and the triangle C(t,u) of that derivation, integrate C²[(m²−t−u)²−4tu]^(3/2) over √t+√u<m against dν(t)dν(u), then multiply by [e²/(2π²)]²/(64πm³d). This requires the specified production vertex, independent final modes and d. Neither the static strength alone nor G alone fixes extra production amplitudes.
* For conserved transverse currents and orthogonal Euclidean squared momenta Q,R, the minimal stress projection after stripping charge is J A, J=2QR/(Q+R). A second reading of the same type must use the same curvature completion.

**Certified synthetic discriminator.** In the single extra vertex of LAW-0206, contract the current-current metric response with the transverse traceless projector nn−zz in the cited convention. At K=Q+R the measured stripped insertion is M=J[A+λK²]. Thus λ=(M/J−A)/K² at any nonzero orthogonal pair. The frozen value 1/1024 gives .650610352 at (.25,1). The predicted (1,4) value is .350238971. A term J K²(K−5/4)/4096 preserves the first and shifts the second to .386860064. One number suffices only within the single-coefficient family. The separate [two-channel test](../stress/README.md) gives a coupling invisible even to elastic first insertions. Absolute energy, gap, geometry and orientation remain supplied. No physical measurement is claimed.

Run `bash replay.sh` here. Arb displays have absolute errors below 10⁻¹².
