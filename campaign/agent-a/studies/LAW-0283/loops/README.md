# What does the phase response actually measure?

**Independent challenge.** At pure-volume saturation, every occupied edge has exactly the same local phase curvature, 8/3. This holds in isolated hypercubes and on connected strips with winding. The latter have strictly positive winding response at each finite size. It still vanishes exponentially at large size. A second obstruction comes from the geometry itself. Exchanging active centers can keep the complete flat-twist response unchanged.

[Original design](design.md) · [Strip design](strip.md) · [Transfer and exact enumeration](strip.py) · [Results](strip.log) · [Dual extension](dual.md) · [Reassignment checks](dual.py) · [Results](dual.log) · [Lean](Loop.lean)

## A finite tensor with no truncation

Take K=0 and the leading L→∞ coefficient at fixed even cubic period N≥4. The parent supplied the saturation rule and suggested the complementary two-factors. We adopt the [chiral Haar gas](../../LAW-0282/gas/README.md). Here n=N⁴/2 old vertices and n active centers form a 4-regular bipartite graph G. Each active center uses one ray from each of four opposite pairs. The squared determinant contributes 1/75 per active star after source differentiation. The following integer W(G) omits that common factor.

Each edge needs a single power of its source radius squared. Choose which of the two chiral copies supplies it, red or blue. The degree bound two in each copy forces two of each color at each vertex. Each color is a disjoint union of simple cycles. A loop contributes the all-single minor matching and the two alternating double matchings, with phase factors 1 and exp(±2iΦ) for its integrated oriented external phase Φ. Thus W(G) at zero phase sums 3 to the power of the number of loops over all labeled two-colorings. Every 4-regular bipartite graph admits such a coloring by alternating colors along an Euler tour of each component.

Give an edge a color and an oriented current j=0,±1. At a vertex each color has degree two and its two signed currents sum to zero in outward convention. The local tensor has 54 allowed assignments, six choices of red pair times three current options per color. Each occurrence of j on a directed edge contributes exp(2ijφ) for that edge phase φ. This six-state network is an exact contraction. Choices at active centers alone give 1≤W(G)≤54ⁿ.

Each occupied edge lies on exactly one loop in each coloring. Therefore the one-link partition ratio with a phase only on this edge is (1+2cos 2φ)/3. Its negative log has curvature 8/3 at zero. A uniformly selected candidate short edge is occupied with probability 4n/(24n)=1/6, giving mean curvature 4/9 without any transitivity assumption. At a vertex orient all four occupied links outward. The curvature matrix has zero row sums by phase gauge symmetry and mean off-diagonal entry −8/9. These identities describe an external probe on the given graph. They imply no photon dispersion law.

## Same single-bond calibration, different winding

Choose every integer center active. At each integer coordinate of even parity point the corresponding ray in the positive direction, and at an odd coordinate point it in the negative direction. This inward rule decomposes the torus into disjoint 2⁴ hypercubes. Each old site receives one edge along each axis. No loop winds. Exact enumeration on one Q₄ gives the following labeled two-factor counts.

| Total cycles | 2 | 3 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|---:|
| Colorings | 912 | 384 | 1476 | 192 | 6 |

The total weight is 317466. In a second configuration point all axes positively. The red factor using directions 1 and 2 alternately winds by e₁−e₂ in units of the period, and the complementary blue factor uses 3 and 4. A twist θ around direction one assigns phase θ/N to a positive first-direction step. The negative log curvature is 4 times the variance of net cut current. The exhibited coloring has both nonzero and zero currents with positive weight, so the curvature is strictly positive on every finite torus in this family. To audit the large-size inference, keep only axis one positive and the other axes inward.

### Exact transfer of an N×2³ strip

Each transverse block is now a separate strip. A layer is a Q₃ cube with four incoming and four outgoing links at opposite vertex parities. Relabel every other layer by a transverse bit flip so that the incoming vertices are always odd. An even number of layers closes without residual permutation. On each of 2¹² internal colorings retain degree one or two for red at every vertex, with the external color fixed by completion. There are 450 possibilities. Internal paths pair up the eight ports. A path transmits the same current between opposite sides and opposite currents to the same side. Each entirely internal loop has three choices.

There are 6⁴=1296 boundary states. Conserved red population across a slice follows by summing red degree on the two parities and subtracting the common internal edge count. The red and blue current totals are separately conserved. These three labels give 85 symmetric integer blocks T with dimension at most 54. Sum exp(2iθJ) tr(Tᴺ) over them, where J is the sum of their two currents. The second power reproduces W(Q₄) at θ=0. The strip of length two uses a periodic seam unlike the isolated inward Q₄. Its nonzero twist curvature in the log uses that separate seam convention.

| N | Strip weight at zero phase | Twist curvature per strip |
|---:|---:|---:|
| 4 | 472193226 | 10.384676 |
| 6 | 1192871596986 | 8.174025 |
| 8 | 3703747317106986 | 6.061428 |
| 16 | 1.40214 × 10³⁰ | .756327 |
| 32 | 1.53571 × 10⁶⁰ | .00352768 |
| 64 | 2.35543 × 10¹²⁰ | 1.00762 × 10⁻⁷ |

All characteristic polynomials factor over the integers into linear factors. Multiplication back checks each one. The unique largest absolute eigenvalue is 76 at J=0. At magnitude 55 the J=0,±1,±2 multiplicities are respectively 6,4,2 per signed current. All others have magnitude ≤52. Thus for even N the leading twist curvature is 96(55/76)ᴺ with absolute correction O((52/76)ᴺ), since the normalization correction decays faster. Even multiplying by the (N/2)³ strips of a cubic torus leaves exponential decay. The inferred 1/log(76/55)=3.09214 is a scale in graph layers for the twist signal. No elapsed duration or physical length follows. This restricted family carries weight exponentially small relative to inward cubes since 76²<317466.

## Two bounds on competing geometries

**Balanced axial extremum, analytical extension.** Require one edge per coordinate axis at every vertex, including old sites. Then

    W(G) ≤ 317466^(N⁴/16).

Slice perpendicular to axis one. The contracted network is a periodic product of slice matrices whose indices are all six-state edges crossing a cut. Empty cuts have dimension one. Repeated Frobenius submultiplicativity and a final Cauchy–Schwarz bound on the trace give the product of the slice Frobenius norms. Squaring each norm duplicates the slice and pairs all corresponding external legs. Every vertex has exactly one such leg, so the doubled slice has acquired a matched pair along axis one. With indices oriented from center to old, assigning the same current label at both ends is the correct contraction, since each local sum is zero. One can swap the two vertex roles of the duplicate. Repeat on axes two through four. Each final object is the ordinary Q₄, and the four square roots give exponent 1/16 for each original vertex. The inward geometry attains equality. The other balanced patterns choose one of two matchings on each coordinate line. Their 2^(2N³) count has subextensive entropy. The extremum does not cover sites with two edges along one axis.

**Reassignment entropy, post hoc extension.** Retain the unordered multiset of selected tetrahedra of old neighbors. Each tetrahedron is shared by two holes, as checked in [doubled coordinates](dual.py) for all 48 oriented choices about three representative centers. Reflect the first center in the barycenter of the four old sites to get the other. This works on the cover and descends to the stated tori. Draw one dual edge between possible centers for each selected tetrahedron. Choose its active center by orienting toward that endpoint. An allowed orientation has indegree at most one. In a connected component this requires edges ≤ vertices.

* A tree with v vertices has v choices of unused root. Direct edges away from it.
* A unicyclic component has two orientations of its cycle, with outward trees. For a doubled identical facet these two orientations describe the same assignment, so its multiplicity is one.

The product formula agrees with direct enumeration of 57,497 small multigraphs on three to six vertices and at most as many edges as vertices. Reassignment preserves the abstract incidence of old vertices and active stars. The weight W and every flat-twist response agree since the displacement difference of two rays through the center is independent of the center. A localized phase on a particular old-center link distinguishes the two placements, changing its curvature from 8/3 to zero upon moving that active center. Only the flat external connection was fixed in the equivalence test.

For a given center coset A, there are at most eight neighbors in A for a dual vertex outside A, and none within it. In a component with v vertices and a in A, a≤8(v−a). At zero phase the orientations are equiprobable conditional on the multiset. For a tree the expected number of active A vertices is a(v−1)/v. For a unicycle it is a. Thus the conditional A fraction among active vertices is at most 8/9 **in expectation**. The only fluctuations are independent choices of tree roots. With at most n nontrivial trees, Hoeffding bounds the upper tail beyond 8/9+δ by exp(−2nδ²) for δ>0.

There is a sharper endpoint result. If all active centers belong to A, each is a leaf of its dual component, since no other active center can use a facet incident to it. Nontrivial components are stars with k≤8 leaves. Each has k+1 possible reassignments and only one all-A orientation. Since (k+1)⁸≥9ᵏ, the entire all-A family has probability at most 9^(−n/8) in the zero-phase leading pure-volume distribution. Apply the same argument to each of the three cosets. On the disjoint inward cubes all eight tetrahedra share the interior half-coordinate hole as alternative center, giving nine choices per cube. Consequently the full leading coefficient after dividing out L²ⁿ is at least (9·317466)^(n/8)/75ⁿ.

**Limits and checks.** These results bound a pure-volume coefficient, taking strong coupling before the large-size limit. Neither finite curvature interactions nor full-ensemble winding in the thermodynamic limit are controlled. Lean checks the two cut inequalities, local phase algebra, current pairing, conditional mean bound, star entropy inequality and two positivity comparisons. Z3 verifies color pairing and tests actual four-slice winding with and without a seam. Exact enumeration and integer spectral factorization are separate from the Lean statements. Run `bash replay.sh` with the parent toolchain, optionally `--skip-lean`.
