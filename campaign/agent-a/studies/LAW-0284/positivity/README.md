# Mixed saturation and a separated reflection test

[Forecast](design.md) · [Separated extension](mirror.md) · [Lean](Mirror.lean) · [Dependencies](Mirror.log) · [Geometry and Z3](audit.py) · [Output](audit.log)

**Contact obstruction.** Even a single positive sum of raw squared-edge marks cannot have ordinary positive moments at any finite couplings. **Separated obstruction.** In the strong-volume limit the two records in a reflection test can have strictly disjoint supports, arbitrarily far from the reflection plane in lattice steps. At k=0 three of the six eigenvalues in that test are negative. This second conclusion extends to a finite, size-dependent neighborhood. Neither result concerns an arbitrary renormalized physical operator.

## Power constraints

Use the original Euclidean coned D₄ action of [LAW-0283](../../LAW-0283/strong.md), no external phase, m=1 and n old sites. Take L=t⁴, K=k t², t>0, Xₑ=t² fₑ·fₑ on a short edge. Use the four old residue classes modulo 2 identifying bitwise complements. At the top power t⁸ⁿ, all vertices are central. If there are v volumes, r curvatures and b marks, then

    4v+2r+2b=8n,     v and r even.
    v+2bᵢ≤2n for each old class i.

Here bᵢ counts marks on that class. The second inequality follows because each central volume uses one old generator in each class. The parity projection is from [global sign and Clifford reflection](../../LAW-0283/saturation/README.md). Hence odd b vanishes at this order. All b marks on one class imply r≥3b. Around k=0 the single-edge second and fourth moments of X start at most at sizes O(k⁶), O(k¹²). These are bounds on allowed powers, with no assertion of nonzero coefficients. For four marks r is a multiple of four, with r≥4 if two marks repeat a class. For four distinct spokes of one legal facet the facet average is therefore 6400+O(k⁴), using the parent constant term and its nonzero denominator. The polynomial quotient statements assume the strong limit is taken in fixed finite volume with leading partition Pₙ(k⁴) nonzero.

## A stronger all-couplings obstruction for raw powers

Let S=Σₑ wₑ Xₑ over short edges, all wₑ positive. At any finite L,K the coefficient of S^(4n) in the sense of its unnormalized moment is independent of interactions except for the scaling t^(8n). Indeed every term uses 8n old generators, exhausting all old slots. Any extra mass monomer at an old site or interaction vanishes. The same count gives S^(4n+1)=0 identically. At zero external phase the [chiral Haar generator](../../LAW-0282/gas/README.md) has nonnegative coefficients. The Q marks act by radial Laplacians with positive multipliers, including on repeated edges. At least one coefficient is positive. Select all n integer centers with four positive axial rays, a four-regular graph. Assign axes one and two to the first lift and the rest to the second. Every vertex has degree two in each lift. Thus for these 4n distinct chosen links the unnormalized product is t^(8n) 8^(4n) W with W≥1 the corresponding graph coefficient. In particular ⟨S^(4n)⟩≠0 wherever Z≠0.

For a positive classical representation the moment matrix of S^(2n−1) and S^(2n+1) would have to be positive semidefinite. Its lower right entry vanishes and its off-diagonal entry is nonzero. The same obstruction survives the strong limit at any fixed k where Pₙ(k⁴)≠0. This rules out a literal simultaneous scalar moment interpretation even after this positive linear coarse graining. High powers involve repeated coincident marks. Such an algebra need not describe a sequence of physical measurements, and its failure alone is no reflection test.

## A test away from the reflection plane

Take an even cubic period N, integer s≥0 and N≥4s+4. Let h=2s+1. Reflect x₄→−x₄, with fixed planes 0 and N/2. Use the standard geometrical reflection on real singlet sources. Spin(4) conjugation by a Clifford reflection compensates orientation reversal in the action. Dot products are unchanged and products of even marks commute. Write θ for this reflection with complex conjugation of scalar coefficients. The following positive-time observables occupy only heights h and h+1/2, strictly inside the half box.

    d=e₁+e₂+e₃,   y₀=0,   yᵢ=d−eᵢ for i=1,2,3,
    vᵢ=yᵢ+h e₄,   F=(1/2,1/2,1/2,h+1/2),
    Aᵢⱼ=X_{F,vᵢ} X_{F,vⱼ},    i<j.

Consider M_{ij,kl}=⟨(θ Aᵢⱼ) Aₖₗ⟩. At k=0 in the strong limit the four marks must meet all four old classes once. Reflection preserves each class, and the four vᵢ have distinct classes. Thus only complementary pairs can give a nonzero entry. Each possible contribution to such an entry is nonnegative because the remaining n−1 volume stars are doubled and all radial derivatives act on the positive chiral generator.

### A constructive positive entry

To exhibit M_{01,23}>0, first take h=1.

1. Activate every integer center. For axes j=1,2,3 choose the positive ray if coordinate j is even and the negative ray otherwise. Along axis four choose +e₄ on the two vertical columns through y₂,y₃, and −e₄ elsewhere. The signs are constant vertically. Every old site has degree four.
2. Remove centers 0 and D=d+e₄ with their stars. The missing old incidences lie at e₁,e₂,e₃,−e₄ and at d, y₁+e₄, y₂+e₄, y₃+e₄. Activate E=(1/2,1/2,1/2,−1/2) with rays to e₁,e₂,e₃,d. These four unit displacements are mutually orthogonal.
3. Reverse only the fourth ray at y₁. This moves its vacancy from y₁+e₄ to y₁−e₄. The remaining old holes are the two at −e₄,y₁−e₄ and the two at y₂+e₄,y₃+e₄.
4. To extend the separation, for j=1,…,s flip the fourth ray at each yᵢ−2j e₄ for i=0,1 and at each yᵢ+2j e₄ for i=2,3. This transports precisely those holes to the required heights −h,+h. The bound on N prevents wrapping across the other fixed plane.
5. Fill with the four marks from θF and F. Both centers are distinct from E and from the active integer centers. Each marked center has degree two, all other occupied centers and all old sites have degree four. Orient Euler tours of each connected component and assign outward-from-center edges to one lift and the other edges to its complement. Each lift then has degree at most two, with all degrees accounted for. Its weight is positive.

This gives an unnormalized scaled entry at least 8⁴·75^(1−n), since the unmarked stars carry 1/75 and the four marked edges give 8 each. Signed coordinate permutations of the first three axes about F, with an even number of coordinate sign reversals, act by all 24 permutations of the leaves. These preserve both fixed planes and the action, allowing the same Clifford compensation when required. The six-pair matrix therefore consists of three copies of [[0,c],[c,0]] with the same c>0. The combination A₀₁−A₂₃ has negative reflection norm −2c. Its mean is also zero by spatial permutation symmetry. This is a real-source violation of reflection positivity on the specified even composite subalgebra, without a coincident source between the two halves.

## Quantitative finite window

For |k|≤1 and t≥1 divide all raw numerators and Z by t^(8n). A four-mark term scales as t^(4v+2r+8−8n) and surviving exponents below zero are at most −4. In the leading coefficient, every correction away from k=0 has r≥4. The same power statements hold for Z without the insertion. Let η=75^(−n) and T=(258048)^(4n). The [Gaussian Gram bound](../../LAW-0282/bound/README.md) permits a cost 256 per mark, and 4096+3072 per whole simplex for the interaction. At most 4n interaction factors survive by old degree. Put a=48n(4096+3072). Then

    Σ_{j=0}^{4n} aʲ/j! ≤ (a/(4n))^(4n) exp(4n) ≤ T.

The first inequality inserts (4n/a)ʲ≥(4n/a)^(4n) in the sum. Hence deviations of each four-mark numerator and Z from the strong k=0 values are bounded by 256⁴ T (|k|⁴+t⁻⁴). Choose 2^(4q)>16·256⁴ T/η, |k|≤2^(−q), t≥2^q. Each deviation is then below η/8. The limiting raw off-diagonal is at least η and the limiting denominator is at least η. The reflection norm stays negative. At N=4, q=2510 suffices. This deliberately very conservative window quantifies existence only. The signs concern finite boxes at arbitrarily chosen separations. The result does not establish a volume-independent magnitude, a negative continuum norm, or a failure for every possible choice of physical operators.

[Lean](Mirror.lean) proves 12 implications from the degree, nilpotence, separation, matrix and error hypotheses. [Z3 and enumeration](audit.py) check the powers and controls, and explicitly verify the construction, degrees, orientations, complementary classes and permutation group at N=4,6,8,12 for all indicated heights. The chiral generator, reflection action, facet class identification and majorant are analytical inputs. Run **bash replay.sh** with the parent environment. The option **--skip-lean** omits only Lean recompilation.
