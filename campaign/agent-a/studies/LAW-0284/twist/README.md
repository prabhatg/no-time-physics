# An odd electromagnetic harmonic with even total spinor winding

**A neutral spinor can do it.** Keep every charged interaction of the [coned model](../../LAW-0283/strong.md). At unit monomer and K=0, add one neutral Dirac determinant on one specified periodic line. For even side N≥4 the leading first harmonic in the joint expansion is

    [Lᴺ bᴺ cos φ] log Z = 8(16/25)^(N/2).

At side four this gives 2048/625. The new b is the neutral hopping strength. Here and below cosine coefficients sum the two opposite Fourier coefficients. The geometry of this line and its neutral kinetic term are supplied. This finite-box result gives neither an electron spectrum nor a macroscopic signal. A second test on a ring gives an explicit zero for a different choice of neutral transport.

[Ring design](design.md) · [bulk extension](bulk.md) · [negative control](parity.md) · [line prediction](line.md) · [Lean algebra](Ring.lean) · [line checks](line.log) · [ring and bulk checks](twist.log)

## Which charge can appear?

Assume independent twists for species with separately conserved number, common Spin(4) links with full Haar integration, and no other interactions sensitive to a flat center sign. Apply [LAW-0283's sign transformation](../../LAW-0283/flux/README.md) to every spinor at once. It shifts every species phase by π. Thus a nonzero joint Fourier term has even total winding Σwᵢ. With integer charges qᵢ in chosen units and one applied phase φ, its harmonic number is

    Σ qᵢ wᵢ = 2q₁ (Σwᵢ/2) + Σ_{i>1} (qᵢ−q₁) wᵢ.

All multiples of gcd(2q₁,q₂−q₁,…) are allowed *by this parity alone*, since 2e₁ and eᵢ−e₁ are available integer vectors. With all charges odd the period still divides π. A charge pair (1,0) or (1,2) permits a first harmonic, (3,0) only multiples of three. Use a common charge unit before translating these statements to physical flux. A neutral scalar is blind to the Spin sign. A neutral spinor can wind once alongside the charged one, even for opposite directions.

A common spin boundary sign is absorbed in Haar holonomy. An imposed *relative* sign is extra species data. Summing it independently over ± removes the odd terms in the two-species test. Independent link ensembles also kill them by separate center symmetries. With a common connection the combined loop can be a rotational singlet. Neither even total winding nor a visible first harmonic identifies the spin or multiplicity of a freely propagating charged particle.

## Unchanged charged action, a neutral line

**Analytic derivation.** Use the periodic coned D₄ lattice, with old sites at odd coordinate sum in the integer grid. Follow x₁ at zero transverse coordinates. The line alternates integer centers and old sites. Let P be covariant forward shift along it with Dirac links U, no electromagnetic phase. Multiply the original weight by det(I−b(P+P†)). Scalar hopping here refers to the absence of a Clifford vector in the hopping matrix. The field is a Grassmann spinor. Take periodic signs for both species. Write W for the unnormalized Dirac trace of the ordered holonomy on this line.

1. A neutral odd winding costs at least N hops. At order bᴺ its two orientations contribute −2W by the cycle permutation sign and reality of the Spin trace. Each marked line link in W must now occur oddly in the charged integrand under its own Haar sign, each other link evenly. This uses K=0.
2. An oriented volume contains at most one marked link. At a center the two axial rays are opposite and cannot belong to the same facet. At an old root there is only one radial edge. Thus Lᴺ is necessary. At equality each line link occurs once. An old root would also require three long edges from its line vertex to transverse leaves of its attached center. No other eligible volume can repeat any such edge. The transverse end cannot root a marked volume, and the other center adjacent to the same line vertex has different transverse leaves even at N=4.
3. At every line center c the two center-rooted volumes now use opposite axial rays and the same three transverse leaves c±eⱼ, j=2,3,4, by link parity. There are eight choices. Leaves at different centers are disjoint. The two oriented facet determinants have opposite signs in this ray ordering. All selected terms are distinct so the exponential factorial cancels.
4. To evaluate the charged determinant use one four-vector source per ray for the opposite bilinears in f. Eliminate the three unit-mass leaves. Each has opposite cross blocks γ·t U and −U† γ·t, giving the center block A I with A=1+Σ|tⱼ|². Eliminate the center. For transport between the two axial endpoints the center determinant contributes A⁴ and one propagator A⁻¹. Each axial source occurs only once, so only this open transport or its reverse is possible. The product of the two axial gamma matrices sits between the endpoint transports.
5. The coefficient of the product of three squared radii in A³ is 6. The three pairs of derivatives yield 2³ times three Kronecker deltas. The two orientation tensors contract on those indices to 3! times the fourth delta with the opposite-facet minus sign. The remaining gamma sum gives 4I. Hence the local transfer per choice is −6·8·6·4/120² = −2/25 times the ordered two-link transport. Leaf holonomies cancel. Multiply by eight for the choices.
6. On the reduced cycle of ℓ=N/2 old sites, a nonzero winding uses all transfers in a single direction. The permutation sign (−1)^(ℓ−1) combines with (−16/25)^ℓ to give −(16/25)^ℓ. This also applies to the two distinct parallel paths at ℓ=2. Summing orientations gives −2(16/25)^ℓ W cos φ. Two independent Haar SU(2) traces in W each have mean zero and second moment one, so E(W²)=2. Multiplication by −2W and Haar averaging give the stated positive result. No products of lower terms contribute to this odd coefficient of log Z, since any such product requires an odd term already at both minimum degrees.

In the unmodified charged theory this also gives

    [Lᴺ cos φ] ⟨W⟩ = −4(16/25)^(N/2).

W is gauge invariant and **odd** under the flat center change of variables. Its expectation changes sign under φ→φ+π. The original partition function stays π-periodic. The nonzero coefficient survives sufficiently small changes of K by finite-volume analyticity at the monomer point. No claim follows at large L, in an arbitrary bulk neutral theory or after a thermodynamic limit.

[Exact checks](line.py) contract an explicit five-slot mixed determinant over all signed Clifford permutations, using small Gaussian integers including all intermediate sums. Inclusion-exclusion isolates the three shared derivatives. Z3 rejects any old root and accepts a center assignment on each side 4,6,8,10,12. These local and combinatorial checks support the derivation. They do not integrate the entire box by brute force.

## Two solvable controls with added kinetics

**Ring, all orders.** On a separate even ring, introduce two shifts with the same spin transport and independent seam phases. Use either scalar hopping with P blocks Uⱼ and M=(I−aP)(I−aP†), or Clifford hopping with P blocks (γ·nⱼ)Uⱼ and M=(I+aP)(I−aP†). The latter costs supplied local unit rays transforming in the local vector frame. Both shifts are unitary and 0<a<1. Use b for the other species. The two mass terms are 1+a² and 1−a² respectively. These are controls with changed charged dynamics.

Taking the cycle determinant of each factor reduces det M at phase θ to |det(I−x exp(iθ)H)|² with x=aᴺ and H the spin transport round the ring. Even length removes the relative minus. Each of the two chiral blocks of H is Haar SU(2). For Clifford transport a unit Euclidean gamma vector exchanges chiralities with unit quaternion blocks, so the two paths take disjoint alternating Haar factors. For one block with trace χ,

    |1−x exp(iθ)χ+x² exp(2iθ)|² = Aₓ(θ) + Bₓ(θ)χ + x²(χ²−1)
    Aₓ(θ) = 1+x²+x⁴+2x² cos(2θ)
    Bₓ(θ) = −2x(1+x²) cos θ.

χ is twice a coordinate on the unit three-sphere. Its moments of degrees 0 through 4 are 1,0,1,0,2, so the three trace polynomials are orthonormal. Setting y=bᴺ, charged phase φ and neutral phase 0, the common-link integral is

    Z = [Aₓ(φ)Aᵧ(0)+4xy(1+x²)(1+y²)cos φ+x²y²]²
      = (u+v cos φ+w cos 2φ)².

The first cosine coefficient v(2u+w) is strictly positive for x,y>0. At y=0 it vanishes. A relative sign reverses v. The leading normalized coefficient is 8(ab)ᴺ as N grows. With a=b=1/2 the rate −ln[(first/mean)/8]/N approaches ln 4.

| N | Single species second / mean | Mixed first / mean | Mixed second / mean |
|---:|---:|---:|---:|
| 4 | 0.0155635 | 0.0311232 | 0.0156816 |
| 8 | 6.10342e−5 | 1.22068e−4 | 6.10361e−5 |
| 16 | 9.31323e−10 | 1.86265e−9 | 9.31323e−10 |
| 32 | 2.16840e−19 | 4.33681e−19 | 2.16840e−19 |

A sharp negative control uses scalar transport for one species and Clifford for the other. Multiply the positive-chirality SU(2) link block by −1 on two consecutive edges. Each scalar holonomy is unchanged, while each alternating Clifford holonomy acquires one minus sign. Thus the Clifford twist alone can be shifted by π, and by the common transformation so can the scalar twist. **Opposite charge parity is insufficient.** This independent-link argument concerns the isolated ring. The charged volume pair on the coned line produced *two* contracted gamma matrices at one center, giving scalar transport there.

**Bulk, leading order.** As a separate deformation add both charged and neutral unit-mass hoppings on every coned edge, with respective couplings h,b, setting L=K=0. Choose the same scalar transport or the same oriented Clifford transport for both, fixing reverse blocks by Hermiticity or anti-Hermiticity respectively. A winding in x₁ costs at least N steps per species since each step advances at most one. At equality each step advances one and each path is simple. Link signs pair both species on the identical cycle. The two directions of each winding and E(W²)=2 give +8 per positive cycle in [hᴺ bᴺ cos φ] log Z. Orientation signs cancel between species since N is even.

A shortest cycle misses the half-integer centers. From an old site one can move by e₁±eⱼ to an old site, or by e₁ to a center. Centers only return to old sites by e₁. Each positive cycle visits the x₁=0 layer exactly once. With B denoting transverse nearest-neighbor adjacency, take the return coefficient at the origin of the trace of the Nth power of the two-state matrix with rows (B,1),(1,0) on the periodic transverse grid. Multiply by N³/2 for the starting sites of each type. The counts for N=4,6,8 are 3904, 265896, 15747584 respectively. Direct sparse walks agree through N=12. This full-box coefficient needs the extra charged hopping too.

## Scope and replay

The charge unit, background phase, neutral hopping, line choice and site steps are inputs. The loop counts supply no proper duration or physical length. A fundamental metric remains compatible. There is no dynamical photon, isolated charged pole, measured dark abundance or mass calibration here. Assigning the neutral species to dark matter would require its own bulk kinetic theory, lifetime and production history. A first harmonic in a partition function gives no conductance prediction without a physical current, Hamiltonian and experimental boundary conditions.

Run `bash replay.sh` with the parent environment, or add `--skip-lean` for the computations alone. [Lean](Ring.log) proves the two-species parity algebra, character expansion, cosine identity, positivity and sign products. [Python](twist.py) uses exact Laurent coefficients, integer FLINT determinants at N=4 for a=1/2, b=1/3 and four phases, and Arb enclosures for the normalized table. The determinant check concentrates holonomy on the last edge and uses degree-four trace quadrature on each Haar block. Z3 across both scripts returns 12 unsat and 7 sat on the stated parity and geometry checks. All-size graph and Haar arguments are analytic. No numerical fits or external observations enter.
