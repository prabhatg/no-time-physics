# Which metric does the source see?

[Extension](extension.md) · [Complete local contractions](metric/README.md) · [Assembly](d4.py) · [Raw result](d4.log) · [Inversion tests](characters/README.md) · [Error bound](challenge.py)

## Two site types, no link lengths in the action

Use the [oriented simplex weights](../LAW-0281/simplex/README.md), a scalar monomer of positive mass m and normalized Haar Spin(4) links. Write L=λ/m⁴, K=κ/m². Here m=1 in the probes. The labels below are external Fourier coordinates. A link contributes by incidence only. Consider the translate of D₄ with odd coordinate sum. Its holes lie on the even integer coset and the two half-integer cosets. Around an integer hole take ±eᵢ. Around a half hole take the eight half-sign vectors reaching the odd sublattice. They form four opposite pairs of orthogonal axes. For each hole take the 16 choices of one vertex in each pair, then cone to the hole. Each simplex has four short spokes and six long sides. Each determinant of four unit spokes has absolute value 1, so 48 simplices occupy coordinate volume 2, the correct volume per old vertex. Nearest-neighbor links among old vertices have displacement ±eᵢ±eⱼ. Short spokes have displacement ±eᵢ or any of the sixteen half signs. There are no links between holes.

Each old vertex has 24 short and 24 long neighbors, 192 incident simplices. A new center has 8 neighbors and 16 incident simplices. There are three centers per old vertex. Direct incidence audits at N=4,6 agree. Signed permutations and the half-Hadamard transformations about an old vertex preserve the D₄ lattice, holes and facets. A reflection reverses simplex orientation. Internal Clifford reflection conjugates each link, preserves Haar and reverses both epsilon vertices, compensating that sign. In particular scalar products have full F₄ symmetry in the symmetric phase. The formulae use the infinite lattice. Cubic even periods preserve the local sums and sample its Fourier transform through this order. The cubic period itself need not have full point symmetry. A quotient by ND₄ preserves it.

## Exact connected answer through total degree two

Let Qₑ=fₑ·fₑ. The endpoint source sums Qₑ(rᵀ h r) times the average of the two endpoint phases, once per short bond with unit direction r. The midpoint replaces that average by a phase at the center of the bond. For either choice divide the connected covariance of opposite momenta by the number of old vertices and tr h². Call its constant U and its coefficient of |q|² S. Contacts are retained. These are specific composite sources. Neither response is itself the gravitational action.

A center flip kills unequal motifs at second order. A free triangle edge lets us integrate the triangle first even with two squared marks. Use the [56 marked topologies](metric/test.log). For each of the five roots enumerate the six choices of curvature spokes and the single four-spoke volume. At least one mark touches its active star, the second touches the star or the first mark. Include both record orders. Rotate the canonical facet to 48 facets per old vertex. This construction retains links shared by probes. It gives

    m² ⟨Qshort⟩ = 32 − (625664/25) K² − (20992/5) L² + O₄
    U(traceless) = 1280 − (9437184/5) K² − (20983808/75) L² + O₄.

The unscaled covariance carries m⁻⁴. Conjugation by a Clifford generator at every site conjugates Spin(4) by an automorphism, induces an improper orthogonal transformation of the gamma vector and reverses both vertices. Changing variables in the Grassmann bars and spinors cancels both Jacobians. Even dot products are unchanged. Hence odd total degree vanishes. A mean of 32 already occurs in independent site Gaussians. It cannot diagnose order. The actual candidate order test is long-range, gauge-invariant shear with nonzero positive spin-two residue.

Use the [long-root harmonic normalization](characters/README.md) with E=(S₂−S₁)/4. The purely short-root orbit polynomial in the design would have coefficient −8E modulo the four rotational structures, since its plus-minus-cross difference is −1/2 after normalization. Agent B's 8 to 1 cancellation follows. In the long harmonic convention,

    E_end = 20 − (736512/25) K² − (65024/15) L² + O₄
    E_mid =       (768/25) K² +   (2752/75) L² + O₄.

This changes a physical inference. Even the zeroth order split can be moved by where the same record is tagged. For an invertible regular constant matrix M the inverse response slope is −M⁻¹SM⁻¹. In the traceless subspace the inverse fifth coefficient is −E/U(traceless)², giving −1/81920 for the free endpoint. The uniform trace eigenvalue is 1280−4·11648=−45312 there. The finite inverse at zero momentum already fails a massless exchange. The bare two touching marks have covariance eigenvalues −128,384. They are Grassmann insertions without a simultaneous positive classical length interpretation.

| Test | Endpoint S free | Midpoint S free | Fierz–Pauli target up to scale |
|---|---:|---:|---:|
| Axis cross | −80 | 0 | 1 |
| Axis plus | 0 | 0 | 1 |
| Diagonal cross | 0 | 0 | 1 |
| Diagonal plus | −60 | 0 | 1 |
| Longitudinal | 2712 | 1536 | 0 |
| Mixed gauge | −80 | 0 | 0 |
| Transverse rank one | 984 | 512 | 0 |
| Two diagonal units | 3856 | 2048 | 0 |
| Oblique | 1192 | 2048/3 | 0 |
| Reflected cross, plus | 0, −60 | 0, 0 | 1, 1 |

The [full vectors](d4.log) include all K² and L² responses. All six vectors obey C=4A and E=−A/2 in the [independent rank-five fit](characters/match.log). The gauge constraint C=−2A would force A=0 for such a kinetic kernel. That comparison is diagnostic only. The Ward identity belongs to the action. The two trace-free slopes in the regular inverse already suffice to reject the endpoint. At zero coupling the midpoint has no TT stiffness. At first harmonics N=8,256 endpoint diagonal plus moves from −70.32936 to −60.01144, axis cross from −78.97719 to −79.99900. The difference from the analytic slope is deterministic O(N⁻²), from the cosine remainder. At this order no wrapping ambiguity arises for N≥8. No sampling noise or independent Gaussian bins.

### Lattice controls

[Exact comparison](compare.py) · [All eleven columns](compare.log). At zero interaction on a homogeneous graph take one edge per opposite pair, weight a=(rᵀhr)/|r|². Let B be unsigned vertex-edge incidence. Cov(Q)=640 I−256 BᵀB follows from the local moments. Hence S times tr h² for unit n is −160 Σa²(n·r)² +512(Σa)Σa(n·r)². Use the same endpoint rule throughout. The first two columns count allowed invariants, the last columns are computations. Different edge sets have different normalization.

| Geometry | Uniform | q² | Axis cross, plus S | All nine proportional to FP? |
|---|---:|---:|---|---|
| Coordinate Freudenthal | 7 | 38 | 2372/3, −520/9 | No |
| Projected Freudenthal | 3 | 11 | −335/9−5√5/2, −305/18 | No |
| B₄ axial | 3 | 9 | 0, 0 | No, missing shear |
| B₄ all cube diagonals included | 3 | 9 | −2720/9, −1360/9 | No |
| F₄ long edges alone | 2 | 5 | 0, −80 | No |
| F₄ coned, short probe | 2 | 5 | −80, 0 | No |
| O(4) | 2 | 4 | Equal by symmetry | Requires Ward identity |

These controls have exact algebraic rank tests. The projected basis has Gram I−J/5. The coordinate version in #602 has a smaller orthogonal symmetry. Only the coned short probe above has both mixed corrections here. The full Freudenthal has an independent [off-diagonal probe](parity/README.md).

### Beyond the truncated series

The [connected-cluster argument](bound/README.md) extends with incidence 192 and w=4096|L|+3072|K|≤1/10100. Indeed exp(2w)−1≤1/5049 and (1+(7/5)⁴/5000)¹⁹²<7/6. For either finite lattice family this excludes a massless pole for local marks in this domain. Each fixed series coefficient stabilizes on sufficiently large quotients. Absolute convergence gives the infinite-volume result.

Here is a conservative [rational bound](challenge.log) even on the tiny midpoint signal. Multiply both couplings by complex u and take radius 1/r with r=5050w<1. For each pair the jth coefficient is bounded by 986912 rʲ at unit mass by Cauchy's estimate, vanishing for graph support distance greater than j. For each of 24 initial edges, either endpoint can reach at most (4j+1)⁴ doubled-coordinate sites, each incident to at most 24 short edges. Each unit Frobenius-norm source contributes at most one and the cosine slope at most (j+2)² because each step has length ≤√2. Thus multiply by P(j)=24·2·24(4j+1)⁴(j+2)². The ratio P(j+1)/P(j) decreases and is below ten for j≥3. Bound the even remainder by the larger series 986912 P(4) r⁴/(1−10r). At L=K=10⁻¹⁶ this gives under 5.87×10⁻¹⁹ per slope, resolving the endpoint split. At L=K=10⁻²⁵ even the midpoint E=6.74133×10⁻⁴⁹ is resolved with error below 5.87×10⁻⁵⁵. These points demonstrate nonidentity. Their values have no inferred physical scale.
