# A three-family test beyond the tangent bundle

**VERIFIED input and scope.** This is the example {6732, 2, 1} of Anderson, Gray, Lukas and Palti, [arXiv:1202.1757](https://arxiv.org/pdf/1202.1757), Figs. 1–3, (3.3) and (3.7). Their database already reports two Higgs pairs, charge-based ranks $(2,1)$ and permission for dangerous operators. Those are controls. We ask which maps actually exist, what motions can change the ranks, and what survives arbitrary flavor rotations. No priority claim. See also [1106.4804](https://arxiv.org/abs/1106.4804), [1906.09373](https://arxiv.org/abs/1906.09373) and [2406.19191](https://arxiv.org/abs/2406.19191) for constructions and vanishing questions.

**CONDITIONAL physics.** Use classical holomorphic visible-bundle deformations of a smooth regular member with the given free involution and Wilson line. Keep a regular equivariant superpotential about the split point. Assume that its cubic tensors are the descended cup products, up to nonzero gauge and common normalization factors. No extra charged fields, nonperturbative operators, singular integrated thresholds, or supersymmetry breaking enter. These tests precede fitting the hidden sector or electroweak vacuum.

## Independent reconstruction

**VERIFIED.** Use the ambient space and signs in [the normal-direction calculation](shape/invariant.md). The line-bundle columns are in [geometry.py](geometry.py), with the last two twisted by the odd character. The Wilson projection selects even $u^c,d^c,e^c$ and odd $Q,L,H$. For a Koszul mask $I$ take cohomology of $L-\sum_{i\in I}Q_i$, total degree $q-|I|$. A projective factor of dimension $n$ gives nonnegative monomials in degree zero or all strictly negative Laurent exponents in degree $n$. Other terms vanish. The differential removes one equation, multiplies by it and projects, with exterior sign. [koszul.py](koszul.py) checks the exact square, including parity. A single involution negates seven coordinates.

**VERIFIED on a nonempty open subset.** [products.py](products.py) uses two deterministic integral specializations, SHA-256 on bytes (equation index, seed 1 or 2, exponents), first two bytes modulo 101 minus 50. Both avoid all 32 fixed components, as their six equations restrict there to linear forms of rank three on the corresponding projective plane. Smoothness at either particular seed is untested. Nonzero minors modulo 1000003 give lower bounds in characteristic zero. For the single-degree survivors the adjacent ranks are forced by square zero and exactness in the other degrees, and the Euler characteristic fixes what remains. The two-degree exceptions have zero first differential and no possible higher arrow reducing the mask and raising total degree. Thus the claims hold on an open set of the irreducible polynomial parameter space that intersects the smooth free locus assumed from the example. Special points can lose minors.

| VERIFIED sector | Cover $H^1$ even, odd | Cover $H^2$ even, odd |
|---|---|---|
| Each $T_3,T_4,T_5$ | 1,1 | 0,0 |
| $F_{12}$ | 1,1 | 0,0 |
| $F_{45}$ | 2,2 | 0,0 |
| Each $F_{34},F_{35}$ | 0,1 | 0,1 |
| $S_{21}$ | 1,1 | 0,0 |
| Each $S_{42},S_{52}$ | 4,4 | 0,0 |
| Each $S_{43},S_{53}$ | 2,2 | 0,0 |
| Each $S_{45},S_{54}$ | 1,2 | 1,2 |

**VERIFIED.** Here $T_i=L_i$, $F_{ij}=L_iL_j$ and $S_{ij}=L_iL_j^{-1}$ on the geometric side. Include Serre-dual reverse arrows. All other off-diagonal blocks vanish, and the diagonal contributes no bundle tangents. This gives 15 invariant bundle tangents before gauge quotient. There are three descended tens and three family five-bars, two doublet pairs and no Higgs triplet. The three-family index survives small deformations. [Full table](koszul.log).

## Why a single holomorphic Higgs pair cannot remain locally

**VERIFIED in the classical family.** The [independent shape audit](shape/invariant.md) found the missing invariant parameter $\lambda$. There are 20 polynomial shape parameters and one extra direction. The latter mixes the two equations $P=c+2d+E$, $Q=c+E$ by a nontrivial extension. Its dual connecting map on the Higgs classes is multiplication by $\pm\lambda$ on a common two-dimensional factor. Both source and target are odd before the Wilson projection. This calculation survives simultaneous motion of the 45 bundle block. It refutes extrapolating the polynomial zero to every nearby shape.

**VERIFIED filtered construction.** Denote the 45 block by $B$, the extension of $L_1$ by $L_2$ by $A$. Build
$$
0\to B\to V\to A\oplus L_3\to0,\qquad D=V\times_{A\oplus L_3} A .
$$
The 45 arrows lift together from the two projective lines in the shape audit. The 21 extension persists since its difference bundle has only first cohomology. Hom from $L_1$ to $B$ is acyclic, and Hom from $L_2$ or $L_3$ to $B$ has only first cohomology. These statements continue locally by semicontinuity and the index. The exact sequence for $A$ then gives constant first cohomology and zero second cohomology for Hom from $A\oplus L_3$ to $B$. The extension classes can be chosen locally as free parameters, taking invariants by averaging. Their tangent directions together with 21, 45 and 54 exhaust the table.

**VERIFIED formal scope.** All line bundles extend in the displayed ambient shape family, so every shape tangent lifts. The parameter family spans all 21 invariant shape and 15 invariant bundle directions at the origin. Over a small extension of local Artin rings, lift its parameters freely. The difference from another lift of the same marked pair is a first-cohomology class with coefficients in the square-zero kernel, modulo infinitesimal gauge. Match it by changing parameters in that kernel and absorb the coboundary. Induction gives formal coverage, without uniqueness at the reducible point. **CONDITIONAL** Analytic completeness uses the local deformation comparison for the pair. This does not classify remote components, singular sheaves or the full heterotic deformation complex.

**VERIFIED.** The graded pieces of $\wedge^2D$ are $\det B,A\otimes B,\det A$. The middle is acyclic by 14,15,24,25 and the two determinants have only first cohomology. Also $A\otimes L_3$ is acyclic by 13,23. Thus
$$
0\to\wedge^2D\to\wedge^2V\to D\otimes L_3\to0
\quad\Longrightarrow\quad
H^2(\wedge^2V)\simeq H^2(B\otimes L_3).
$$
The isomorphisms respect the involution. The same argument works over infinitesimal thickenings by filtering by powers of the maximal ideal. The only varying complex for these pairs is the two-by-two connecting map. In regular local bases its matrix is $\lambda C$ with $C$ invertible. Both holomorphic orders along an arc are $\operatorname{ord}\lambda$ or both infinite. A rank-one locus is absent here. Restriction to a subset satisfying additional vacuum equations cannot create rank one without changing the mass law.

## Do the charge-permitted products exist?

**VERIFIED exploratory result.** In the ordered mask basis $T_3$ and $F_{12}$ carry $d_0$ for even and $d_1$ for odd, with masks empty and 1234. The $T_4,T_5$ representatives have mask 5 and d exponents $(-1,-2)$ for even and $(-2,-1)$ for odd. The down Higgs classes have mask 6. Multiplication gives the nonzero up pairings $T_3 T_i\to H^2(F_{3i})$ for opposite parities and $T_i F_{12} F_{3j}$ for $\{i,j\}=\{4,5\}$ with the projected parities. Each displayed nonzero has a unique top contribution up to sign. A scalar triple product requires the full mask and all fourteen exponents equal to minus one. The up test can equivalently pair with the dual of its target. Lower-mask corrections cannot reach these lengths. Thus for any nonzero conventional up and down Higgs choices the split quark ranks are exactly two and one.

**VERIFIED exploratory result.** In $T_3 F_{12} F_{45}$ only mask 56 of the last class can contribute. For even $F_{45}$, $d_0^2,d_1^2$ test $(-3,-1),(-1,-3)$. The 68 columns have differential rank 66, rising to 68 after adjoining both residue rows. For odd $F_{45}$, $d_0d_1$ tests $(-2,-2)$, raising 63 to 64 on 65 columns. [rational.py](rational.py) computes both kernels over the rationals on the same input matrices. The two even covectors are independent and the odd one is nonzero. This establishes a baryon coupling $u^c_3 d^c_{12} d^c_{45}$ and both $Q_3 L_{12}d^c_{45}$ and $Q_3 L_{45}d^c_{12}$ in the split basis, up to convention-dependent signs. Antisymmetry acts on distinct down flavors.

**VERIFIED all-degree restrictions.** [conditions.py](conditions.py) searches nonnegative integer multiplicities of all seven arrow types without a degree cutoff, imposing the five charge components modulo the common diagonal. The [separate cut proof](shape/weak.md) includes arbitrary neutral electroweak insertions. With Higgs VEVs the up support has rows 111,100,100 and down has 100,100,100. These are upper bounds. Even allowing lepton VEVs the ranks are at most two each. Additional reverse arrows would allow both full supports. Integrating out a block invertible at the origin preserves regularity. An inverse Higgs determinant is neutral on the two charge cuts. Nonregular thresholds carrying those charges require a separate analysis.

## Can a flavor rotation remove the dangerous exchange?

**VERIFIED algebra, exploratory.** Write $e$ for the $d^c_{12}$ covector. In the five-dimensional space of negative-hypercharge doublets the map into $Q\otimes d^c$ has rank four at a generic split point. Two Higgs directions supply independent $Q_4 e,Q_5 e$ outputs. One $L_{45}$ direction supplies $Q_3 e$ and $L_{12}$ supplies $Q_3$ times a nonzero covector on the other downs. Only one null direction remains. This statement allows arbitrary redefinitions of leptons and Higgs doublets.

**CONDITIONAL tree-level test.** In fact three independent directions remain visible after right-handed down-squark exchange. At the Standard Model symmetric point the baryon tensor is $u^c_3\otimes(e\wedge b)$ for a nonzero $b$ on the 45 space. On the four doublets excluding $L_{12}$ the down map lands in $Q\otimes e$ and spans that three-space. The charge search proves the stated support constraints even after regular singlet dressings, and the necessary minors persist on a neighborhood of the generic split point. Choose a down basis with $e,b$ the first two covectors. For any finite positive Hermitian inverse mass-squared matrix $G$, contraction of the conjugate baryon tensor with $G e$ has a component $\pm G_{00}\ne0$ along the second flavor. Hence the induced operator on doublets has rank at least three, kernel dimension at most two. No three-dimensional lepton subspace can evade it. This argument permits non-diagonal kinetic metrics and arbitrary invertible flavor changes. It assumes all three quark families remain in the effective theory. The matrix for the scalar exchange must be positive after heavy fields are accounted for.

**UNRESOLVED.** This is one dimension-six tensor in the effective theory. Its absolute size, matching to light mass eigenstates, cancellations against other exchanges, running and hadronic matrix elements are unknown. Neither a decay channel nor a proton lifetime nor an experimental exclusion follows. For the physical motivation of testing the product see [Smirnov and Vissani](https://arxiv.org/abs/hep-ph/9601387).
