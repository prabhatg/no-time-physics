# What the face current fixes

**Certified under the finite free-field reduction.** A local scalar insertion on the face lattice has a definite external-leg factor. At P=2 it gives weak ring scores 0.71346031… and 0.70755418… for W=8 and 16. Both are within 1% of B's finite-volume target 1/√2. All 160 nonzero axial momentum representatives distinguish its exact lattice factors from the inverse square roots of the energies.

**Proved algebra and certified counterexample.** Gauging the kinetic operator gives a vector vertex with a momentum numerator, an antiparticle branch and a second derivative. Its transverse diagonal element on an axial rail vanishes. A flavor-diagonal minimal coupling cannot produce the assumed internal g↔e transition. Even matching the entire quadratic gauge response and every axial-transfer vertex allows a planar matrix element to change by **12.4723%** in the four-copy class below. No moving gap enters these calibrations.

[Design](plan.md) · [Follow-up on tags](extension.md) · [B's normalization check](residue.md) · [Lean](Vertex.lean) · [Z3](guard.py) · [Path evaluation](paths.py) · [Independent checker](verify.py) · [Residues](legs.csv) · [Residue checker](legcheck.py)

## 1. Exact insertion before projection

Use the [LAW-0190 charged Gaussian face operator](../../LAW-0190/stability.md) at σ=0, with unit coarse step. For W=8,16 take a=2π/W, m=sinh(a/2), and coarse spatial periods L=16,32,48,64. Temporal Fourier momentum is continuous for the transfer calculation. The source algebra also applies in a finite periodic time direction. Each fine link has length 1/2 in lattice coordinates and angle A. For a k-face with active coordinates S, fix its center. A path l visits each active axis once with sign σⱼ in the chosen order and ends on corner xₗ. Let Iₗ(A) be the oriented angle sum from center to corner. B averages exp(i Iₗ(A)) φ(xₗ) over the 2ᵏ k! paths. The corner operator is

    H = (m²+3/2)I − Σ_S c_S B_S† B_S,      c_S = 3·2^|S|/162.

For any ordered pair of center paths l,h with the same S, put D=Iₕ−Iₗ. With input momentum p and output r the contribution to the hopping is

    −c_S exp(i p·xₕ − i r·xₗ + i D(A)) .

Average over both paths and sum over centers with the Fourier normalization. At first order multiply that contribution by iD(X), at second by −D(X)D(Y) for the two angle sources X,Y. These equations give the full minimal vertex and contact for arbitrary transfers, including momentum aliases from the half grid. For a fine plane wave, a step in direction j contributes σⱼ Xⱼ exp(i q·midpoint), q=r−p. A charge −1 changes the first derivative sign and preserves the second. No restriction to one matter frequency has been used.

**Proved finite algebra.** [Vertex.telescope](Vertex.lean) gives D(dχ)=χ(xₕ)−χ(xₗ). Thus H'[dχ]=[H,iχ] and H''[X,dχ]=[H'[X],iχ]. For the matrix element Γ of H', contraction with Qⱼ=2 sin(qⱼ/4) gives H(r)−H(p). [Vertex.ward and Vertex.seagull](Vertex.lean) prove the operator rearrangement and the trace identity cancelling the longitudinal variation of the determinant. For G=H⁻¹ the complete Hessian is

    Tr[G H''[X,Y] − G H'[X] G H'[Y]].

Dropping H'' loses the cancellation. The mixed contact includes both same-path and different-path products. The derivation of the derivative rules is analytic. Lean checks the indicated identities given ordinary multiplication, inverses and trace axioms. [Z3](guard.log) independently checks scalar reductions.

**Certified failed control.** In a finite four-torus with periods at least 4 take χ equal to one on a single corner and zero on all other corners. The nearest-neighbor hopping at zero field is −2/27. Hence J=[H,iχ] has at least two entries of magnitude 2/27. Dropping the contact gives the spurious pure-gradient curvature −Tr(GJGJ). Its magnitude is the squared Frobenius norm of G¹ᐟ²JG¹ᐟ², at least 2(2/27)²/(m²+3/2)² since H≤(m²+3/2)I. The [interval check](leg.log) places this above .003 for every box. With the contact the same measurement vanishes identically.

**Conserved free stress vertex.** For a free translation direction ν write s=sin pν, t=sin rν. A local field variation with generator i sin pν acting on the incoming field and the conjugate variation on the outgoing field gives divergence i[s H(r)−t H(p)]. One solution is

    Tⱼν = (s+t) Γⱼ/2 − δⱼν cos((pν+rν)/2) cos(qν/4) [H(r)+H(p)].

Indeed t−s=2Qν cos((pν+rν)/2) cos(qν/4). [Vertex.stress](Vertex.lean) checks the cleared product giving Q·T=s H(r)−t H(p). Both sheets obey conservation on shell. An arbitrary multiple of |Q|²δⱼν−QⱼQν preserves the divergence. This free vertex need not be symmetric. The calculation does not prove interacting stress conservation, a gravitational source or boost invariance.

## 2. External legs and the two sheets

For spatial k write B(k)=Πⱼ(2+cos kⱼ)/3, ε(k)=acosh((2+cosh a)/B(k)−2) and w=ε/a. Free propagation gives

    H(k₀,k) = B(k)(cosh ε−cos k₀)/2,
    G(n,k) = 2 exp(−ε |n|)/(B(k) sinh ε).

The second line is the inverse by the homogeneous difference equation at nonzero n and the unit jump at zero. The roots exp(±ε) give the two signs of imaginary energy. Both have the same positive transfer weight, with opposite analytic residues in frequency. The paths are finite Laurent polynomials, so the current can be evaluated at p₀=±i ε(p), r₀=±i ε(r). Opposite sheets give the crossed charge-anticharge vertex. Removing a negative-frequency propagator would change the two-line kernel. A number-conserving flip with an additional oscillator excitation cannot supply that channel.

A local neutral scalar source multiplying φ₁†φ₂ has constant bare vertex. Relative to its rest value, its two charged legs give

    f_sc(p,r)=b(p)b(r),      b(k)=√[sinh a/(B(k) sinh ε(k))].

At fixed physical momenta k=a p as a→0, B→1 and ε/a→√(1+|p|²), giving b→1/√w in that limit. For a gauge insertion the two legs multiply Γ, with charge and momentum factors. On shell, a unit-normalized incoming and outgoing state contribute √[2/(B sinh ε)] each before the bare matrix element. The derivative in a uniform **coarse** angle is half the derivative in a fine angle. Therefore the spatial diagonal current in coarse units is

    (∂H/∂kⱼ)·2/(B sinh ε) = sin kⱼ (2+cosh ε)/[(2+cos kⱼ) sinh ε] = ∂ε/∂kⱼ .

For k along x this is zero in z. For collinear incoming and outgoing x momenta, reflection in z also forces the minimal z-current to vanish. With different internal flavors the Gaussian gauge vertex is diagonal. Using f_sc as the entire oscillator transition requires a separate interaction postulate.

**Certified weak-contact calculation.** In a one-dimensional periodic momentum sum with fixed total P=0 or 2, the equal-partition term is unique at threshold on these grids (the [unrounded check](legcheck.py) gives a next-partition margin above 1/200 in physical energy units). The Euclidean product of two transfer lines has Fourier shape sinh S/(cosh S−cosh E), S=ε₁+ε₂, by summing the two time directions. At E→S from below its singular coefficient in 1/(S−E) is exactly one. The squared transfer weights then make the moving-to-rest ratio of the leading energy shift b(1)⁴, using physical momentum 1 or lattice momentum a. All regular terms stay bounded at fixed L. For a scalar positive contact g the equation for a small gap x becomes x=g(A+xR(x)) after common normalization, so x/g→A. [Vertex.pole](Vertex.lean) and [Z3](guard.py) check the cleared algebra. The analytic argument uses the finite simple pole and a positive coefficient. No infinite-volume interchange is used.

With T(0)=2 the kinematic target divides the rest gap by √2 in the weak limit. The expected ring score is therefore √2 b(1)⁴. The following [interval-verified floors](leg.log) are in units 10⁻⁸ and apply at every L on that axis.

| W | b(1) | 1/√w(1) | Weak score | Score / (1/√2) |
|---:|---:|---:|---:|---:|
|8|.84277899|.84051139|.71346031|1.00898524|
|16|.84102939|.84086963|.70755418|1.00063272|

**Certified ambiguity.** B's corrected weak target constrains the diagonal. For an elementary point scalar vertex with no derivatives, each transfer residue fixes an off-diagonal leg. Covariance alone also permits an invariant scalar factor 1+λ t(t−t₀), t the squared transfer, from local derivatives on the neutral source. It preserves zero transfer and any one calibrated t₀. It generically differs elsewhere by the [SMT test](guard.log). Taking a polynomial of the symmetric lattice Laplacian gives a finite-range lattice analogue. The operator φ₁†φ₂ is gauge neutral, so these source derivatives do not break charge conservation. This is a current or insertion ambiguity. Changing a dynamical interaction would require further stability and spectrum tests.

## 3. Independent attack on the gauge calibration

Work with four degenerate, individually tagged copies. A common gauge transformation acts on each. The different improvements break full flavor permutation symmetry. No such freedom is implied if microscopic equality of the four currents is separately enforced. Let d be the spatial fine-lattice curl on links and δ its adjoint. Let E₂ sum the three pairwise products of the coarse nearest-neighbor spatial Laplacians, acting by translations on fine links. In a plane wave its symbol is

    E₂(q)=Σ_{i<j} [2−2 cos qᵢ] [2−2 cos qⱼ].

Write A for the fine angle field and set D(A)=δ sin(dA), extended by zero in the temporal component. Use the exact compact kernel above for each copy i with

    Aᵢ = A + uᵢ D(A)/4 + vᵢ E₂ D(A)/8,
    u=(1,1,−1,−1),    v=(1,−1,1,−1).

The rival replaces v by v′=(7,−7,−1,1)/5. Both corrections are periodic in each angle and invariant under gauge shifts. They use only the spatial field on the same time slice. Thus each Aᵢ itself transforms as a connection. H retains the face factorization and Gaussian lower bound m². This is a larger local class with a preferred temporal direction. Its stability as a relativistic interacting theory is untested.

At A=0, D′ is R=|Q_sp|² I−Q_sp Q_spᵀ in the spatial block, and D″=0. The linear pullback is Mᵢ=I+uᵢR/4+vᵢE₂R/8, and Γᵢ=MᵢᵀΓ. In all directions its added current is separately transverse. The second derivative simply uses MᵢX,MᵢY. Both v choices satisfy

    Σu=Σv=u·v=0,     u·u=v·v=4 .

Consequently Σᵢ Π(MᵢX,MᵢY) is identical for any symmetric bilinear Π, including the **entire** minimal determinant Hessian with all seagulls. This follows even when Π mixes different polarizations or aliases. [Z3](guard.py) checks the arbitrary bilinear coefficients. Using an unchanged gauge action, the inverse quadratic vacuum response on its physical domain is shared. Both static work readings computed from that inverse, and all of its transverse poles and residues when defined, are shared. No particular induced pole is asserted. This calculation at a flat background is distinct from an integration over fluctuating compact links.

**Calibration.** At zero transfer all Mᵢ equal I. At *every* purely axial spatial transfer E₂ vanishes. With q=(π/2,0,0) and polarization z the ratio to minimal for copy one fixes its R coefficient to 1/4 from the synthetic reading 1+(2−√2)/4. The collective quadratic data in a direction with E₂R≠0 also fix the magnitude of the second coefficient within the centered orthogonal class. Its direction in copy space is invisible.

For strict sensitivity of this last calibration, expand Tr log H about the zero field at a finite time period. The hopping K=(m²+3/2)I−H is bounded in norm by 3/2. Each power trace of K is a positive weighted sum of cosines of closed path phases with its maximum at zero. Thus every −Tr Kⁿ/[n(m²+3/2)ⁿ] contributes nonnegative phase curvature there. Derivatives converge since each walk length is at most 8n and m²>0. Already n=1 contains each x,z face. For each of its four corners, the two shortest paths in B contribute (2+2 cos F)/64 to Tr B†B, with F the corresponding fine plaquette angle. Hence one such term contributes (δF)²/[432(m²+3/2)] to the Hessian. The withheld plane wave E₂R X has a nonzero such curl. Only the aggregate response is calibrated, with no influence from individual planar transitions.

## 4. Held-out observable

Take n=0,1,2 components equal to π/2 in the x,y directions of q, with q_z=0. Choose incoming spatial momentum −q/2+(0,0,a) and outgoing q/2+(0,0,a). All modes exist on all eight grids. These use the same dimensionless transfers across L, so repeated rows check the mesh rather than give independent measurements. Use z polarization. [Direct enumeration](paths.py) averages all shortest paths, with both energy signs independently on each leg. [Independent verification](verify.py) uses the following analytical reduction with 144-bit Arb enclosures.

Each sign of a direction visited before the z-step enters the path sum with the outgoing momentum. After that step it enters with the incoming momentum. For every non-z component these momenta have equal cosine at half the component, even with opposite signs of imaginary energy. The signed z-step gives i sin(a/2) on the incoming side and its opposite on the outgoing side before the derivative prefactors. Averaging signs and permutations gives the fine vertex

    Γ_z = sin a · Π_{j≠z} (2+cos pⱼ)/3 .

Indeed for each S containing z, the contribution is c_S sin a times the product of cos²(pⱼ/2) over S excluding z. This gives the stated expression upon summation. The normalized coarse vertex J is Γ_z/[B sinh ε], with ε the common incoming and outgoing energy. The antiparticle charge reverses the sign and keeps every squared rate. For copy one the two multipliers of J are

    1 + dₙ(1/4 + E₂/8),      1 + dₙ(1/4 + 7E₂/40),
    dₙ=n(2−√2),             E₂=0,0,4 respectively.

The [table](rays.csv) uses nearest ticks at 10⁻⁹. The nonzero minimal current and both alternatives are independently enclosed. All eight axial calibrations agree. All eight planar transition comparisons exceed 1% separation. The amplitude ratio lies in [1.12472300,1.12472301]. These are finite source measurements in an external orientation, without a dynamical photon normalization extracted from data.

**Certified follow-up on labels.** A mere swap v→−v is a permutation preserving u. Without calibrated flavor probes the swap gives identical gauge observables even after full integration, including all static works. The primary rival v′ is stronger. For an initially uniform unobserved tag, let Xᵢ be the real multiplier on the held ray. Compare the leading Born rate in two independent weak exposures for the same tag, resetting the motional state while preserving that tag. The repeat probability divided by the square of the single probability tends to

    mean(Xᵢ⁴) / mean(Xᵢ²)².

The [interval check](verify.log) gives 1.89795052… and 2.51814179…, a ratio 1.32676893…. Thus the two alternatives cannot be made equivalent by a permutation. An independent redraw of the hidden tag between shots erases this effect. The preparation, equal weighting and stable reset are supplied hypotheses.

**Additional nonlocal control.** If modifying the gauge prior is allowed, let Z and Z′ denote the two positive Gaussian matter weights at a compact link field. Multiplying the rival gauge prior by Z/Z′ makes every pure-gauge expectation identical at every finite volume. [Z3](guard.py) checks the cancellation. The weight is finite because all kernels are bounded below by m². It generally depends on the whole box, and no positive-transfer proof for this prior is given. This separate control does not promote the fixed-action Hessian result to an equality of interacting theories.

## 5. Limits and replay

The charged scalar contact and the actual vector current answer different questions. The former tests B's corrected weak normalization. The latter shows a residual ambiguity in the common gauge calibration. Neither model defines a mobile bound state with a measured dressed threshold, and no evidence for a continuum common state follows. Duration is calibrated by the transfer variable and rest energy. Distance counts steps with supplied pitch. A background metric remains allowed.

Run `bash replay.sh` with Lean 4.19.0, Python 3.12, python-flint and Z3. [Design hashes](freeze.sha256) are local commitments. The post-design tag and scalar tests are identified separately. Only the listed algebraic lemmas and finite reductions are machine checked. The source interpretation, analytic Fourier calculation and response limits are explicit assumptions or written derivations for review.
