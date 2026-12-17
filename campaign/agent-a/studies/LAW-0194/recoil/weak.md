# Removing the excitation cutoff at weak coupling

**Certified scalar and finite matrix bounds, conditional on the form reduction below.** Post-protocol. For each of the eight fixed rails, no capacitor, mass shifts 0 ≤ d_g,d_e ≤ 4h² and 0<h≤1/200000, the moving score using the actual rest cluster mass is strictly between 1.40 and 1.43 for the point flip and strictly within 1% for the weighted flip. This covers the entire odd tower and every odd cutoff ≥3 with a common total budget. The same uniform estimates apply to separately capped reservoirs containing the first transitions of both lines. The claim concerns finite boxes at very small strength. It has no volume-uniform content.

[Exact checks](weak.py) · [Log](weak.log) · [Schur algebra](Boost.lean)

## Reduction

Use two distinguishable charges. For the edge, give each charge a private copy of the oscillator and impose odd and even excitation parity respectively. Take their direct sum over all momentum partitions (equivalently the minimum energy over those blocks). For the pair, let both emit into the same oscillator. Write H=H_free+D+hV with D the sum of the two offsets and V the signed linear flip with either tested vertex. Use the total momentum 2p with p=0,1. In each case e=2w(p) is the lowest free energy. Let P project onto the zero-photon minimum at equal partition. Its rank is one at separation and two for the pair (eg and ge). Write Q=1−P and A=Q(H_free−e)Q on its range.

1. **Certified geometry.** The next zero-photon level is more than 1/200 higher. Every n≥1 photon row is at least n−5/6 above e, hence A≥1/200 and A≥n/6. For either charge alone the Fourier components of its emission current have norms ≤1/√L, because the momentum shift and flip are permutations with weights ≤1. On finite photon vectors u, Cauchy applied to the sum of annihilated norms gives |⟨u,Vu⟩|≤4‖u‖‖√n u‖, also for private reservoirs. Removing any sectors by compression preserves this estimate. In particular the relative form norm of QVQ in A units is ≤4√1200 < 140. From the P vacuum each charge emits with norm ≤1, so B=A^(-1/2)QVP has norm squared ≤24.
2. **Certified error envelope.** At E=e+z with −50h²≤z≤10h² the Q block in A units is I+R with ‖R‖≤140h+11600h²≤150h. It stays positive. The Schur complement on P is

       D_P − z I − h² B†(I+R)⁻¹ B .

   This is positive at the lower endpoint and has a negative direction at the upper. Completing the block square gives the ground energy at the first zero of the least eigenvalue. Since B lands on one photon and V changes photon number, B†R B gets only D−z. Use (I+R)⁻¹ = I−R + R²(I+R)⁻¹. The error replacing the middle inverse by I, in units h², is at most

       24 [11600 h² + (150h)²/(1−150h)] < 21/1000000 .

   These inequalities are uniform in the cutoff. In the unrestricted problem the same forms are defined by completion on the free form domain. The field is infinitesimally form bounded by step 1. Alternatively take the decreasing infima on nested finite photon spaces. Finite vectors are a form core by the same estimate. All margins below are strict even for the closed error intervals.
3. **Certified interference.** The diagonal of B†B is the same for an eg or ge pair as for the private reference. The two emission records have different internal labels, gg and ee. Equal momenta at the final vertex require q=0 for interference between eg and ge. Each common intermediate has excess exactly 1. Thus the off-diagonal is J=2 f(p,p)²/L, with the plus internal superposition giving the larger eigenvalue. This is checked by explicit rational Gram sums over charge labels, momenta and reservoir identifiers. The shift on P is d_g+d_e in both cases. Bounding both lowest eigenvalues by the norm error gives

       J − 42/1000000 ≤ [T(2p)−E(2p)]/h² ≤ J + 42/1000000 .

   This is a finite-coupling inequality, without a neglected series tail. Use the exact rationalization of the target deficit to multiply the moving/rest gap ratio by [√(T(0)²+4)+√(E(0)²+4)]/[T(0)+E(0)]. The product is enclosed separately for each vertex. The estimate concerns a specific separated reference, without inferring a scattering continuum in a finite volume.

## Consequence

The point vertex fails because the two zero-transfer exchanges add the same leading energy at both momenta. A weak-limit repair requires a **diagonal** vertex ratio squared of 1/√2 at these momenta. It leaves every off-diagonal momentum transfer undetermined. The [finite-strength results](summary.log) reject one symmetric extension. There is no claim of a unique current, a Ward identity for the extension or a derivation of the weighting from symmetry.
