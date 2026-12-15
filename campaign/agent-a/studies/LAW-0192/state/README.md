# What can one order vacuum predict?

**Certified for four finite orders.** The same charged Gaussian state gives a neutral Wick contraction and, with specified external circuits, a retarded conserved response. A four-channel ratio on one sample separates two field preparations. There are two obstructions to promoting this to a unified current. A single scalar Hessian with the stated causal support vanishes. On the largest order the field changes the commutator in a direction inaccessible to smooth transport of the original variables.

[Primary protocol](../protocol.md) · [Circuit extension](ports.md) · [Sign test](signs.md) · [Field comparison](field.md) · [Lean](../Ward.lean) · [SMT](../guards.py) · [Replay](replay.sh)

## Time ordering and the determinant

Use the fixed-size 3+1 LAW-0188 histories, replicate 0. G has unit modulus on covers from earlier row i to later column j, with phase Aᵢⱼ. Set K=i(G−G†), Y=|K| and W=(Y+K)/2. Opposite charge gives W(−A)ᵀ=W−K. A gradient acts by unitary conjugation. Lean proves the telescope on arbitrary paths in cleared additive units, cancellation around a loop, conjugation through products and the root and trace implication given uniqueness of the positive root and similarity invariance. These hypotheses hold by finite Hermitian diagonalization. Thus even singular W and Y are covariant. At zero field Y is real symmetric. At opposite fields K changes to −conj K, so Tr Y is even.

With Wᵢⱼ=⟨φᵢ φⱼ†⟩, time ordering on an earlier row requires W−K there. Thus

    F = W−iG = [Y−i(G+G†)]/2.

The protocol's W+iG† orders the other way. We retain [that run](anti.csv). It gives F†, flipping the phase and preserving the sign comparison. We adopt a complex Gaussian amplitude ratio det F(A)/det F(0) and action −i log of the ratio. This assumes a field-independent measure and normalization of the inverse covariance. SJ alone fixes neither. An arbitrary field-dependent multiplier preserves normalized two-point functions.

**Certified singularity.** [Graph checks](audit.log) give 11, 6, 7 and 13 isolated events. All their F rows vanish, including at finite field. Removing these rows is insufficient as a general prescription. For an isolated four-event diamond gauge three links to one, order endpoints then arms and put R=[[1,1],[1,z]], T=R†, D=diag(1,−1), s=|sin(arg z/2)| and h=√(1+s). With phase orientation chosen so G+G† has off-diagonal blocks R,T, the Y blocks are D(RT+2sI)D/(2h) and (TR+2sI)/(2h). They are positive, including at s=0. [Two exact determinant evaluations](diamond.py) and the squared blocks give

    Tr Y = 4h,      det F = s(1+s)/2.

The reference determinant vanishes even on this connected diamond. A logarithm becomes singular when a previously null direction opens.

**Numerical diagnostic.** Smooth Y to Yδ=√(K²+δ²I). The Hermitian part gives σ_min(Fδ)≥δ/2. Diagonalize the Hermitian matrix Yδ^(−1/2)(G+G†)Yδ^(−1/2) with eigenvalues t. The continuous log is

    Σ log(m/2) + ½ Σ log(1+t²) − i Σ atan(t),     m=eigenvalues of Yδ.

There is no phase unwrap of an enormous product. [Full scan](full.csv) compares E=01 and B=12 at both steps and three regulators. All 24 plane pairs give equal positive signs for the phase curvature. All eight sample/regulator combinations at the two smaller regulators fail the two-step Maxwell gate. [Local rephasings](full.log) pass 10⁻⁸. These are finite differences in a regulator with altered occupations. No oscillatory continuum action or light cone follows. The [continuum control](../energy/README.md) uses a two-mode projection of the same diamond for variance and kinetic energy. A full renormalized continuum action is unresolved.

## A second obstruction from motion of the null space

**Proved algebra and certified witness.** For K(f)=T(f)K(0)T(f)† with T(0)=I differentiable, K′=AK+KA†. For any null q, q†K′q=0 by Ward.tangent. The [integer witness](../energy/check.log) instead gives absolute normalized slopes above .000765 and .000252 in the two planes on 1024. This excludes differentiable linear transport on these same variables even allowing loss. For any positive decomposition K=W−V agreeing with SJ at zero, normalized q gives a=q†Wq, b=q†Vq, a(0)=b(0)=0 and a+b≥|q†Kq|. Both cannot be two-sided differentiable since their derivatives would vanish at a minimum. The [SMT guards](../guards.log) check the occupation inequality and exclude quadratic growth of both. This also excludes finite-mode differentiable vacuum amplitudes vanishing on q, whose squared norms grow quadratically. A floor on kernel occupations, more variables with cancellations in the commutator, or nonsmooth state preparation changes the hypotheses. Comparing two preparations below does not implement a pulse changing one into the other.

## A response with two histories

**Proved support restriction.** On a simple finite graph numbered in topological order, let H be a link response. Assume H is symmetric, vanishes for later input destination than output destination, and each row has zero incidence at every vertex, including the boundary. Symmetry leaves only inputs ending at the same vertex. They form a star. The incidence test at each source kills its sole surviving coefficient. Ward.response proves this for arbitrary scalars with additive zero. A twice differentiable single-field gauge-invariant action has the symmetry and Ward properties. Its Hessian therefore cannot directly be a nonzero retarded response of this type. The statement does not constrain an inverse computed with causal boundary conditions, grouped slices, open reservoirs, or mixed derivatives in distinct histories.

Use two independent equal-charge flavors and the neutral observable O=(φ₁†φ₂+φ₂†φ₁)/√2. For a source Hamiltonian −jO at u and a readout at v later, Wick contraction at fixed background gives

    Rᵤᵥ = ⟨[Oᵤ,Oᵥ]⟩/i = 2 Im[Wᵤᵥ conj((W−K)ᵤᵥ)] = Im[Kᵤᵥ conj(Yᵤᵥ)].

The last equality is checked in Z3. A positive rescaling of G by g scales R by g². The commutator is zero off covers, even with spacelike correlations. At zero field R=Y on covers. Form a signed loop cᵤ in the inclusive past of u and a signed loop dᵥ in the inclusive future of v. Use flux cᵤᵀA₊ as the source and dᵥOᵥ as the readout current. The mixed quadratic functional is

    A₋ᵀ [ Σ dᵥ Rᵤᵥ cᵤᵀ ] A₊.

The source is complete before the readout starts. Both divergences vanish by loop closure. This is the linear response term for independent difference and mean histories. It omits noise and nonlinear terms. Freezing W during a pulse avoids using a later input to reselect the initial state. These are extra, separately instrumented couplings. No equality with minimal electric transport, the cavity vertex, or an induced photon is asserted.

**Certified survey.** Connected inclusive cones have a loop iff edges−vertices+1 is positive. [Two graph constructions](audit.py) count 0, 1, 58, 873 eligible covers in ascending size. [All 932 gains](ports.csv) exclude zero. At 1024 there are 809 negative and 64 positive. Shared loops can make responses dependent. [Z3 and CaDiCaL](signs.log) agree that separate sign choices per source and detector cannot make the last graph uniform. An explicit rectangle suffices. Its disjoint circuits follow the two arms shown between each pair of endpoints.

| Circuit | Start | Middle events | End |
|---|---:|---|---:|
| Source 1 | 10 | 62, 69 | 108 |
| Source 2 | 1 | 15, 26 | 119 |
| Detector 1 | 478 | 886, 895 | 1021 |
| Detector 2 | 729 | 942, 972 | 1022 |

**Certified exploratory comparison.** The rectangle was selected after the zero-field scan. No held-out frequency claim. [Background](field.log) uses Aᵢⱼ=1.3(tᵢxⱼ−tⱼxᵢ)/2 everywhere on covers at seven-decimal coordinates, matching the spin test.

| Source, detector | Zero field ×10⁴ | Applied field ×10⁴ |
|---|---:|---:|
| 1,1 | [−2020,−2018] | [−2015,−2014] |
| 1,2 | [131,133] | [122,124] |
| 2,1 | [−2522,−2521] | [−2515,−2514] |
| 2,2 | [−876,−875] | [−874,−872] |
| R₁₁R₂₂/(R₁₂R₂₁), unscaled | [−5.36,−5.26] | [−5.75,−5.63] |

Any nonzero multiplicative calibration per port cancels within each preparation. The ratio also discards a common change Y→cY with c≥1, which preserves positivity of both parts. The negative ratio excludes rank one. Conversely any invertible two-channel transfer can imitate either table by allowing a different full linear mixing at the receiver in each preparation. [Z3](ledger.py) verifies the exact inverse formula. Independently inject two known signals at the receivers in each background, monitor leakage and silent trials, and bound additive offsets with disconnected circuits. Ratio error below .13 per preparation keeps the two intervals disjoint. This is a design tolerance, with no sampling errors measured.

## Independent enclosure

[Search](ports.py) proposes a scaled factor Q by floating diagonalization. [Verifier](certify.py) uses integer multiplication to form Y₀=QQ†/S² and check ‖Y₀²−K²‖≤ε² by symmetric row sums. Hence −εI≤Y₀−Y≤εI even at singular K. Indeed the square root preserves order, by integrating A(tI+A)⁻¹ against dt/(π√t) using inversion order and scalar diagonalization. Apply this to each squared matrix bounded by the other plus ε²I, then use √(a²+ε²)≤a+ε. This analytical reduction underlies the rational certificate. Each entry error is at most ε.

For the [complex proposal](field.py), [separate verification](fieldcheck.py) uses S=10¹⁵, T=S². Every rational angle is at most 3 in magnitude. Taylor through degree 44 has remainder less than 1/T and directed rounding gives error below 50/T per component. K error is at most 100N/T and the two norms sum to at most 3N. Add 300N²/T to the realified squared residual bound before taking the root. Since |Kᵤᵥ|=1 on covers and ‖Y₀‖≤2N, allow another 200N/T in the response. The checker regenerates and verifies factors at replay, without treating the eigensolver as an oracle.

## Same-cutoff continuum phase

**Certified exploratory follow-up.** In the [two-mode continuum model](../energy/README.md), project G first. Use centered gauge and the Wilson spokes there. Spatial reflections remove the sine and the reversed centered interval gives zero off-diagonal G+G†. In this basis Y=√15 a I and G+G†=diag(b,c). The shell moments for (a,b,c) have integrands (τ,2,30t(t+τ)) against the retarded measure divided by V, multiplied by the cosine of the phase. [Exact polynomial integration](cut.py) gives

| Moment | a | b | c |
|---|---:|---:|---:|
| zero | 1/30 | 1/6 | 0 |
| E second derivative | −1/4200 | −11/12600 | 1/5040 |
| B second derivative | −1/12600 | −1/3150 | 1/5040 |

Here a is the earlier energy section's coefficient divided by √15. The projected reference is nonsingular even at δ=0. Differentiate −Σ atan(x/(√15 a)) for x=b,c. The phase curvatures divided by √15 are −1/1575 and −23/50400. The ratio is **32/23** with equal signs. [Separate verifier](cutcheck.py) integrates via rational cardinal polynomials of degree eight in each ray variable, sufficient since the shell, volume, phase square and two modes give degree at most eight in each. It checks the derivative through real and imaginary parts of det F. Projection and SJ need not commute.

**Numerical.** [Matched finite projections](project.log) use a centered field and discrete orthonormalization of the constant and time modes. The common normalization cancels. These finite differences and the exact continuum comparison at fixed mode count test boundary and projection effects jointly. They do not separate them from each other or warrant a limit for the full determinant.

## Can the same fields carry the minimal link current?

**Certified exclusion at zero background, conditional on operator conservation.** Let [φᵢ,φⱼ†]=Kᵢⱼ and take a quadratic Hermitian hopping D with real diagonal and otherwise arbitrary complex coefficients supported only on covers and their reverses. Dress the directed hopping by its link phase and the reverse by its conjugate. The phase derivative gives its current. The divergence at vertex v, up to sign and i, is φ†[Pᵥ,D]φ, with Pᵥ the one-site projector. If it vanishes as an operator away from boundary sources, commuting first with φ and then φ† requires

    K[Pᵥ,D]K = a b† − b a† = 0,     a=K eᵥ, b=K D eᵥ.

This necessary test also discards any c-number contact. It is stronger than zero one-point divergence. For a nonisolated v take a component aₖ≠0. Then b=a conjugate(bₖ)/conjugate(aₖ). If the K columns on v and all its neighbors are independent, uniqueness of that expansion forces every incident hopping coefficient to vanish. [Lean](../Ward.lean) checks the final column implication given coefficient uniqueness and scalar cancellation. No differentiability of SJ is assumed.

[Uniform check](minimal.py) and [independent entry reconstruction](minimalcheck.py) reject D=G+G† at every event with both a predecessor and a successor. The [extension](rank.md) uses a Gram matrix modulo 1000003. The [separate verifier](rankcheck.py) performs sparse column elimination directly modulo 65537, certifying nonzero integer minors and hence independence over the complex numbers. The common i in zero-field K drops out.

| N | Interior | Uniform failures | Independent neighborhoods | Interior covers forced zero |
|---:|---:|---:|---:|---:|
|128|37|37|37|17|
|256|117|117|116|283|
|512|329|329|329|2181|
|1024|748|748|748|9348|

Each interior-interior edge has at least one certified endpoint. At 256 event 211 retains 13 possible boundary links after elimination. No feasibility is claimed there. A diagonal term or a matrix supported solely on isolated points passes with no interior current. The instrumented loops also pass divergence by signed incidence but couple to neutral composites. This excludes only this quadratic minimal current on the given finite commutator. Ward identities with charged insertions, boundary exchange, longer paths, additional field currents and a different propagator require their own tests.
