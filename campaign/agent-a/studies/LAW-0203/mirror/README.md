# A gapped local mirror can restore seven unwanted corners

**Certified under an analytical finite-Hamiltonian reduction.** Gapping the ordinary right component of a spatial overlap fermion by a strong symmetric interaction leaves low-energy charged spectral weight at *every* Brillouin corner. This includes the seven corners with large free Wilson mass. At dimensionless strength Δ≥2²⁶ the unwanted modes carry more than 99.91% of the unit addition plus removal weight of the specified left test field at each corner within .01 of zero. A slab has a related obstruction. The bound is uniform in volume and uses no perturbation expansion. The thresholds are sufficient, with no inference of the transition point.

[Primary forecast](plan.md) · [Follow-up after Agent B's review](extension.md) · [Lean algebra](Corner.lean) · [Slab and charges](certify.py) · [Overlap and controls](overlap.py) · [Results](result.log) · [Extension results](overlap.log)

## What was frozen

The primary test uses the LAW-0201 free Wilson slab in units aH, N=16 normal layers and even spatial tori of side at least four. Include both spin components and one family of 16 internal Weyl labels. In the L,R basis the diagonal blocks are ±σ·sin p, with D from L to R given by (Dv)ⱼ=b vⱼ−vⱼ₊₁, b=1/2+Σ(1−cos pᵢ), v_N=0. Couple external links covariantly. Spectral tests use identity links. All lattice pitches, spatial orientations and continuous Hamiltonian time are supplied. A fundamental metric is compatible.

At each far cell take all 32 R modes and add ΔJ, with

    S = (empty + full)/√2,   J = 2(P_even−|S><S|) + P_odd .

This interaction includes a 32-fermion number-changing term and parity projectors. It preserves the internal special unitary rotations on the 16 including Spin(10), spin rotations and parity. The total determinant on the filled state is one. The isolated ground state is unique and symmetric with occupation 1/2 per component, zero charge, no anomalous bilinear and unit addition plus removal energy Δ. The ordinary number symmetry is sacrificed. There is no claim about spontaneous order of the coupled system. The calculation tests one particular mechanism for symmetric mass generation.

## Why the strong-coupling obstruction applies at finite Δ

**Analytical reduction.** For any one annihilator d on this cell define A=[J,d]. Then [J,A]=d. Between even and odd eigenspaces the energy differences are ±1. Moreover ‖A‖≤1 since on either parity-changing block the sign is a unitary acting on the even side (one sign and its reverse). The [exact test](result.log) checks the exceptional four states for both CAR signs. Every other link is between ordinary number states. Unitary basis rotation of determinant one extends this to any normalized spin combination. Let c be a normalized L annihilator with

    [H,c]=−λc−gd,   H=H₀+ΔΣₓJₓ .

Here d and A are normalized Fourier sums on the R boundary. At each position the corresponding local operators are odd. Choose the slab profile vⱼ proportional to bʲ with unit norm and spin eigenvalue λ of σ·sin p. Then g=b v_{N−1}≤13/2. For C=c+(g/Δ)A one has identically

    [H,C]+λC=(g/Δ)([H₀,A]+λA).

Consider any ground vector Ω. For c†Ω use frequencies E−E₀ and for cΩ use −(E−E₀). Their total squared weight is one by the canonical anticommutation relation. For an odd F write M(F)=⟨{F,F†}⟩ in Ω. On frequencies outside the open interval λ±ε the squared residual costs at least ε² times the weight of C. By applying the squared triangle inequality also to c−C the weight outside for c is bounded by

    (2g²/Δ²) [ M(A) + ε⁻² M([H₀,A]+λA) ] .

This tests spectral concentration, without assuming a single coherent pole. For a normalized Fourier sum of odd local operators of norm ≤b' with at most r overlapping translates per center, M≤2r b'². Expand the anticommutator. Disjoint translates vanish and the Fourier coefficients have modulus one over the square root of volume. Thus M(A)≤2.

For the slab each commutator with a local A involves only incident hopping terms. A hop plus its adjoint has norm the absolute hopping coefficient by the two-mode spectrum. Per R component the absolute coefficients sum to at most 7/2+6/2 in the L block and 6/2 for the sine hopping. The commutator has norm at most 2·32·(13/2+3)=608 and support in the radius-one star. Overlapping stars have at most 25 relative translations. With |λ|≤2, ε=.01, the bound is below .0035. At corners λ=0. The origin profile lies mostly on the near layer, the other seven mostly on the far layer. The limiting L symbol has signed orientations +,−,+,− with multiplicities 1,3,3,1. Finite spectral windows alone do not define a topological invariant. Extending the estimate away from the eight corners is exploratory.

**Weak control.** At each unwanted corner the free singular values are at least b−1≥3/2 by the shift norm. Solve for a linear annihilator T with [H₀,T]=−c by inverting this one-body block. Its coefficient norm is ≤1/(b−1) and so is the coefficient entering the interaction at the last R site in Fourier space. Thus the weight inside the window is at most 2(ε²+2Δ²)/(b−1)², by projecting [H,T] and bounding the extra interaction term using M(A)≤2. For Δ≤1/16 this is at most 211/30000. At zero coupling the exact weight there is zero. At intermediate strength these estimates can be inconclusive.

**Exploratory control.** Apply independent J interactions on both L and R at the far cell. At p=0 take an R trial mode proportional to (1/2)^(N−2−j) on j=0,…,N−2. Its coupling to the final L has modulus at most one. The opposite-end residual has coefficient at most 2⁻¹⁵. Dress the final L as above, including its own J. The squared residual is bounded by 2·2⁻³⁰+4·25·608²/Δ², so the outside weight is below .00021. The mirror retreats a layer.

## Direct overlap extension

**Certified bounds with analytical Fourier reduction.** In three spatial directions set uᵢ=1−cos pᵢ, W=Σuᵢ−1, R²=W²+Σsin²pᵢ=1+2Σᵢ<ⱼuᵢuⱼ. Use Hermitian h=γ₄D, D=1+(W−iγ·sin p)/R, γ₄=τ₁, γᵢ=τ₂σᵢ. Hence h=τ₃σ·sin p/R+τ₁(1+W/R). With the same cell interaction on the ordinary R components everywhere, choose c to be the Fourier field of the L eigenvector, λ=±|sin p|/R and g=1+W/R≤2. The previous residual identity holds unchanged. At p=0 g=0. At the other corners g=2.

Bound the sum Z of absolute Fourier coefficients of f=1/R. Restriction to a finite periodic torus folds these coefficients and cannot increase the bound. Each cross-component hopping row has sum at most 1+5Z. The R kinetic row has sum at most 3Z, counted twice for incidence. Group the commutator by displacement, spin and flavor. For each such term the support consists of one site and its translate, with at most three overlapping shifts including zero. Apply the triangle inequality to √M across these groups. The total shifted cap before the √6 factor is 2·32(1+11Z)+1.

The initial binomial expansion in 1−R²/25 bounds Z by Σ(2n+1)²(24/25)ⁿ/5=24005. Each power has frequency support in the radius-n cube, and Parseval plus Cauchy–Schwarz gives the looser square in this sum. This proves the Δ=2³⁸ test but fails to settle 2²⁶.

**Exploratory tightening.** By weighted Cauchy–Schwarz and Parseval,

    Z² ≤ [Σₖ(1+|k|²)⁻²] average |(1−∇²)f|² .

The first factor is below 15 by the cube of radius four and the tail bound 26/4 from shells of size 24n²+2. For vᵢ=Σⱼ≠ᵢuⱼ the differentiated function is

    f + f³ Σᵢ cos(pᵢ)vᵢ − 3 f⁵ Σᵢ sin²(pᵢ)vᵢ² .

[Arb](overlap.py) takes upper bounds on whole cells of [0,π]³ using evenness and permutations. At 64 subdivisions per axis the average square is below .813. Hence Z<4, the shifted cap is 2881 and the outside weight is ≤16(1+3·2881²/ε²)/Δ². This proves the stated overlap window under the reduction.

**Scope.** The chiral labels are local components of a continuous-time lattice Hamiltonian. At an unwanted free corner D=2, the Ginsparg–Wilson generator τ₃(1−D) reverses the ordinary label. A construction using exact gauge-dependent projections has different interactions. Dynamical gauge fields, Gauss projection, soft radiation and interactions that spread through the wall are open. A Fourier field can access the stated charged excitation in this ungauged spectral test. A detector restricted to small momentum transfers would need an independent argument about corner pair production. There is no measured polarization here.

## Anomalies, color and the weak photon control

**Certified.** Use the 16 half-sign weights in five planes with an even number of plus signs. No opposite pair occurs, forbidding an invariant mass bilinear for one chiral representation. All linear and cubic Cartan traces vanish by enumeration. By conjugation into a maximal torus and polarization this tests the perturbative gauge anomaly. Contracting with (−2,−2,−2,3,3) gives the standard 6Y multiplicities. For Q,Uᶜ,Dᶜ,L,Eᶜ,Nᶜ the two inherited assignments each pass color, mixed, gravitational, cubic and even weak-doublet tests for one, three and four copies. No proof of all possible global anomalies is implied.

An exploratory assertion of simultaneous cancellation **failed**. On fixed labels the cubic trace of x(1,−4,2,−3,6,0)+y(1,−2,0,−3,2,4) is −216xy(x+y). Both charges cannot be gauged independently without additional cancellation. The rival is a subgroup test only. One family with standard charges has 14 electrically charged labels per corner, or 98 extra labels across the seven. These count field channels, without inferring distinct isolated particles. With tr(TᵃTᵇ)=δᵃᵇ/2, exact color exchange on 3⊗3̅ gives −4/3 for the singlet and +1/6 for the octet. This color algebra supplies neither confinement nor a nuclear force.

**Certified control under the LAW-0202 continuum reduction.** For a massive vectorlike Dirac probe the Euclidean one-loop exchange in Feynman gauge has scalar numerator coefficient four and vector coefficient two. Expanding the denominator adds −1 to the latter by angular averaging. The pole difference is three. The gamma contraction is checked in the extension. With radial measure d log k/(8π²) this gives 3q/(8π²)=3α/(2π), α=q/(4π). At q=1/8 the coefficient is between .004749430483 and .004749430484 and the leading log at am=1/128 is .02304438 to eight decimal places. This checks normalization, without inserting a Dirac mass for the unpaired 16.

**Proof boundary.** Lean proves the odd inverse signs, geometric recurrence in integer algebra, additive dressing cancellation and scaled inequality implications. Z3 also checks the real-valued implications. The lifting to Hilbert space, finite-volume norm estimates and Fourier identities are analytical. Exact scripts check representative matrix blocks, constants, multiplicities and interval bounds. Reproduce with bash replay.sh.
