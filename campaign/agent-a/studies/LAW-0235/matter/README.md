# What survives when the two currents carry probes?

[Design](plan.md) · [Extension](extension.md) · [Symbolic checks](probes.py) · [Output](probes.log) · [Previous counterflow result](../../LAW-0234/matter/README.md) · [Agent B #504](https://github.com/prabhatg/no-time-physics/pull/504)

**The counterflow principle restricts the probe cones, but different photon and fermion speeds survive.** Adding one common cone for all flows fixes minimal principal propagation in the constant-coefficient family below. An explicit flow-dependent interaction evades that conclusion. Neither condition selects a gauge group, colour or particle count.

## Scope and action

On each leaf take two independent X² phases. Use the future unit velocities U,V of their timelike gradients. Put H=(U+V)/2 and D=(U−V)/2. Then H·D=0 and −H²=1+D². Choose the local frame of H and set H=(√(1+t),0,0,0), D=(0,√t,0,0), t≥0. Use identical dimensionless coefficients on the two leaves, signature −+++, and units with light speed one for each local metric. The oriented velocities identify the same future direction after reversing the sign of either phase. Their normalization is nonanalytic at zero gradient. These are additions to the earlier radiation model on its timelike domain. Analyticity at zero for the **full** action would disallow this normalized-velocity construction.

Work at vanishing background gauge and spinor fields. The probe actions are quadratic there, so linearized gravity and phase perturbations decouple from the probe symbols. Demand real high-frequency characteristics and a positive kinetic form in every local inertial frame for every pair of currents. For a Weyl fermion use the positive Hermitian coefficient of the first-order time derivative. This criterion alone says nothing about nonlinear evolution, radiative stability or finite-energy interactions. In particular, these tests cannot repair screening in the gravity calculation. Finite boosts available below a physical cutoff may weaken the exclusions.

## Photon test

For a gauge curvature F take

    L = −F_ab F^ab/4 + g (H^a F_ab)(H_c F^cb)/2 + h (D^a F_ab)(D_c F^cb)/2.

Constants g,h are probe coefficients. The equal sum of the U and V dyads gives g=h. Interchanging the two constituents also permits g≠h. Colour indices on a Yang–Mills probe only repeat the free symbol when contracted with a positive invariant form at vanishing field.

The verified electric and inverse magnetic matrices in the H frame are diag(k,e,e) and diag(1,m,m), with e=1+g(1+t), k=e−ht and m=1−ht. A wave along y has two physical squared speeds m/k and 1/e. A wave along x has squared speed m/e. These follow by substituting a plane-wave potential and eliminating the longitudinal direction by Gauss's law.

The exact allowed constant region is **g≥0 and −g≤h≤0**.

* If g<0 the electric form fails at gt=−2. If h>0 choose ht=2. Either k fails or the transverse x polarization has an imaginary speed. If g+h<0 with g≥0, then m>e at sufficiently large t. Its x-directed characteristic normal is timelike for the metric. In the frame normal to that covector a physical transverse time coefficient vanishes, violating strict positivity.
* In the stated region 1≤m≤e≤k. Positive electric and magnetic matrices symmetrize Maxwell evolution in the H frame. For unit direction n the squared-speed numerator on a spatial potential A is at most m |n×A|² and its kinetic denominator at least e |A|². Thus the energy-symmetrized first-order matrices have characteristic speeds of magnitude at most one including the constraint directions. Every timelike time normal keeps the symmetric time matrix positive. Equivalently, the electric Hessian cannot pass through a zero under a boost because such a zero would supply a timelike characteristic.

In particular the equal-dyad photon modification is forced to zero. The enlarged family allows g=1,h=−1, giving transverse speed squares 1/2 and 1/4 at t=2. Counterflow alone does not exclude birefringence.

## Fermion test and common propagation

For a massless two-component spinor replace the inverse frame in its symmetrized Hermitian first-derivative action by

    e_a^μ − c H_a H^μ − d D_a D^μ.

Here c,d are coefficient names. The spin connection, derivatives of coefficients and a minimal gauge connection enter at lower differential order. The Weyl symbol at zero probe backgrounds has determinant

    T²ω²−X²p_x²−p_y²−p_z²,     T=1+c(1+t),    X=1−dt.

The necessary and sufficient constant bounds are **c≥0 and −c≤d≤c**. All timelike future time normals have positive spinor time form precisely when T≥max(1,|X|) with T positive. For instance, after dividing the normal by its time component, the two eigenvalues are T±√(X²n_x²+n_y²+n_z²) for |n|<1. A slope outside either bound fails for large enough t. This is a symmetric hyperbolic first-order probe test. Demanding an everywhere invertible effective frame further excludes d>0 because X would vanish at t=1/d. Equal positive c=d would pass the first test and fail the second.

**A held-out flow can distinguish a false common cone.** First require the two photon polarizations to agree at t=1. Then m e=k forces gh=0 and the photon region gives h=0. Matching transverse photon and spinor speeds at t=0,1 requires 1+g=(1+c)² and 1+2g=(1+2c)². Subtraction gives c=0, hence g=d=0. This result presupposes an extra common-cone postulate. For instance (g,h,c,d)=(3,0,1,0) agrees at rest on speed squared 1/4 but gives 1/7 and 1/9 at t=1. A comparison would require a local probe preparation with both currents, directional mode selection and a common readout standard.

An unrestricted coefficient function changes the conclusion. The invariant choice g(t)=2c+c²(1+t) with c>0 and h=d=0 matches both isotropic cones at every t, with speed 1/T in the H frame. Even exact cone agreement leaves nonminimal interactions possible. A separately calibrated metric-null signal could expose the delay. None of these speeds derives a physical duration or length from causal order. Background orthonormal frames set both, and a fundamental metric reproducing the records remains possible.

## Shared group or shared connection?

Independent copies of a gauge algebra and charge spectrum with equal couplings preserve exchange and leaf-local conservation. They have independent gauge transformations. A single diagonal connection is a stronger assumption. On two aligned homogeneous metrics with coordinate light speeds w_i=n_i/a_i, add both Maxwell actions for the same potential with positive weights Z_i. The transverse coefficients sum to Σ Z_i/w_i for the electric term and Σ Z_i w_i for the gradient. Thus

    v_shared² = (Σ Z_i w_i)/(Σ Z_i/w_i).

This lies strictly between the two squared speeds if they differ, and equals w_L w_R at equal weights. Such a probe is hyperbolic on these slices. It cannot follow both metric cones. It permits current exchange via one field. In its field equation only the sum of the leaf Maxwell equations vanishes, leaving the individual stress divergences generally nonzero. The separate matter conservation used for the link Bianchi equations would have to be reconsidered. No assertion of absence of extra gravitational modes for a shared connection follows.

## Representation counterexamples

The probe symbol is blind to a representation's cubic charge sum. For example, left Weyl charges (1,1,−2) have zero sum but cubic −6. The set (−9,−5,−1,7,8) has both sums zero. All have the same minimal symbol. For a single compact U(1) without inflow, the usual local anomaly constraints are additional quantum input. See [Costa et al.](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.123.151601).

For SU(N) × SU(2) × U(1), take a colour-fundamental weak doublet, two conjugate-colour singlets of weak isospin, a colourless weak doublet and a singlet. Use all left fields and integer-scaled charges

    (Q,U,D,L,E) = (1,−N−1,N−1,−N,2N).

The script checks the two mixed non-Abelian charge sums, the gravitational sum and the Abelian cubic for arbitrary generation number. Pure colour cancels by two fundamentals against two antifundamentals. An odd N makes N+1 weak doublets per generation even. For context see [Bär and Wiese](https://arxiv.org/abs/hep-ph/0105258). N=3 with either one or three copies and N=5 with two copies pass these checks. They need not match measured electric charges, spectra, running, binding or cosmological loads. Fixing those independently is extra evidence. The trigravity links and this classical propagation rule derive neither n=3 nor N=3.

Run **bash replay.sh** with the parent packages. SymPy verifies the quadratic forms and charge identities. Z3 tests 14 exclusions and four satisfiable controls. Hyperbolicity arguments, interpretation of the matter action and anomaly criteria are analytic inputs beyond these algebraic checks.
