# From split coordinates to nonsplit couplings

## What was known

**VERIFIED source comparison.** [Buchbinder, Constantin and Lukas](https://arxiv.org/abs/1404.2767), especially (4.7)–(4.9), (5.5)–(5.21) and §6, provide the example, spectrum, extension, generic Higgs loss and charge argument. [Blesneag, Buchbinder, Candelas and Lukas](https://arxiv.org/abs/1512.05322), §5, already calculate the rank-two up Yukawa and the shape-dependent singlet coupling, including ranks one and zero. Their line labels 4 and 5 are interchanged relative to ours. Their $S_{24}$ is our $S_{25}$. In their rank-zero examples following (5.38) the singlet kernel grows to six or four. Here it stays at three. A rank-two matrix acting on three singlets makes a generic VEV massive in the Higgs channel but cannot lift the pair for **every** nonzero VEV. We test this distinction on stable bundles. No priority claim.

**VERIFIED provenance.** PDF SHA-256 values consulted, in the same order, were
~~~text
2f6d94a76c81f1fd511a7153dd80dea256362b8341d86d5fa90dfde5e537b330
abbfa2b42482c4e2bce7baebafafc50a0877986e98b76adba25ad6d4edaa10d7
~~~
Use the actual degrees and (5.9) of the first source. The last one-copy singlet printed as 42 in (5.6) is 43 by the line computation. The quadratic monad blocks have the characters of (5.11)–(5.12), leaving the five associated lines with trivial lifts.

## Lifts

**VERIFIED calculation.** On the tetraquadric the line degrees, in order, are
$$
(-1,0,0,1),\ (-1,-3,2,2),\ (0,1,-1,0),\ (1,1,0,-2),\ (1,1,-1,-1).
$$
Write $F_{ij}=L_i L_j$ and $S_{ij}=L_i L_j^{-1}$, also using these names for their first cohomology fields. A sign on every second homogeneous coordinate and a simultaneous swap act on the four factors. The projective signs cancel in even total degree. The residue is invariant. [model.py](model.py) forms the two ambient pages for degree $d$ and $d-(2,2,2,2)$, with total degree shifted by minus one on the second. Degree −1 kills a factor. Negative top classes use strictly negative Laurent exponents and a minus for swapping a two-chart overlap. Multiplication by the equation is computed in each character. The [smoothness test](smooth.py) uses all 16 charts and 48 fixed points. Properness of the projective singular and fixed incidence sets justifies good reduction as a certificate in characteristic zero.

**VERIFIED extension.** The two quadratic pairs in the monad are base point free. Projecting its kernel to columns 1 and 4 leaves $A=L_2\oplus L_4$ as kernel. See the [nonvanishing and stability proof](stable155/README.md). Tensor the resulting sequence for $U$ with $L_5^*$. The quotient lines 15 and 35 in difference notation have zero $H^0,H^1$ and the 45 difference has zero $H^1$. Thus $H^1(S_{25})\cong\operatorname{Ext}^1(L_5,U)$ on our open. The invariant subspace has dimension three. Each extension in this study can be realized by putting its 25 representative in the same upper block as 21, 41, 43 and optional 23. Pairwise compositions vanish. Integrability holds without truncation. The [physical audit](phys155/README.md) proves the tangent count and formal coverage at fixed generic geometry. This uses the stated vanishing assumptions. At jumping loci additional deformation directions can exist.

**VERIFIED generic reduction.** Define $W$ to be the preimage of $L_5$ in $E$. Every ten comes from $A$ since $D$ is acyclic. In $\wedge^2 E/\wedge^2 W$ the graded pieces 12, 14, 15, 23, 34, 35, 13 are acyclic on our open. Therefore $\wedge^2 W$ computes the five-bar groups and their duals. Its exact sequence is
$$
0\longrightarrow F_{24}\longrightarrow\wedge^2 W
\longrightarrow F_{25}\oplus F_{45}\longrightarrow0 .
$$
In a nontrivial character $h$, $H^1$ and $H^2$ of $F_{24}$ each have dimension one. Both are absent in 00. The last term has $H^1$ dimensions 1 and 2 and no $H^2$. The connecting map is wedge with the 25 extension. It kills $F_{25}$ by a repeated 2. Pair its other component with the dual of $H^2(F_{24})$ by Serre duality. In the weak character the resulting mass coefficients are $M s$ for a two-by-three matrix and a column of three extension coordinates. Its exact sequence gives
$$
h^1(\wedge^2 E)_{01}=4-r,\qquad h^2(\wedge^2 E)_{01}=1-r,
\qquad r=\operatorname{rank}([0,(Ms)^t])\in\{0,1\}.
$$
The rank of $M$ measures how many independent conditions there are on $s$. It differs from the rank $r$ at one vacuum. This derivation rules out late extension corrections to that mass on this family. In particular if $M s=0$ the map $H^2(F_{24})_{01}\to H^2(\wedge^2 E)_{01}$ is an isomorphism. The up pairing of two tens is then exactly the one calculated in $\det A$, up to identifying the one-dimensional dual. This explains why a line-bundle computation suffices after proving transport.

## Exact values and controls

**VERIFIED.** [cech.py](cech.py) uses the tensor Čech differential plus equation multiplication with sign $(-1)^q$ in Čech degree $q$. The product uses ordered Alexander–Whitney overlaps, the permutation signs of the four factors and the Koszul sign. The trace takes the coefficient with all eight exponents −1, all top overlaps and one Koszul generator. A Čech boundary cannot give this Laurent class and the Koszul differential only removes the generator. A mask-one kernel mode $u$ lifts as $u-Hd_Ku$. Every lift is checked closed. Ordered cup products on this resolution induce the usual cohomological product. No strict commutativity or multiplicative Dolbeault identification on cochains is assumed. Wilson projection is on cohomology. Primitives of invariant exact classes can also be averaged in a Dolbeault resolution.

**VERIFIED residues.** [cups.py](cups.py) computes $\mathrm{Tr}(s\smile F_{45}\smile H_u)$ and $\mathrm{Tr}(T_i\smile T_j\smile H_u)$ with the extra sign for reversing 24 in the line fiber. For seed 155 the projected mixing in the software basis is
$$
M=\begin{pmatrix}
-728369058797694&5100070497811794&-3123152671637448\\
-8385301117409406&-10012711199889294&-3365667120516552
\end{pmatrix}.
$$
The vector $(-4517566643288820,2213916259430416,4668867102077983)^t$ gives zero. The first basis vector instead lifts the pair. [Both seeds](cups.log) have rank two per nontrivial character, rank three when stacked, and individual connecting ranks $(0,1,1)$ on the weak kernel in order 01,10,11. Thus even upstairs only one pair survives for these particular extensions. We did not require preserving every upstairs pair. Polynomial nonvanishing of minors on a kernel chart extends the generic rank result to a Zariski open. No probability over vacua is inferred.

**VERIFIED cross-checks.** Two contracting choices and cyclic and reversed scalar products agree. [realize.py](realize.py) checks both mixing matrices against the independent binary formula and compares the formula on all 21 equation generators, two lepton rows and 15 ambient inputs before restricting to the kernel. It reconstructs [the actual extensions](extension.json). For a lepton representative $b$ it solves $D p=s\smile b$ in $F_{24}$, so the lifted pair of components $(-p,b)$ is closed in the triangular convention. It also checks primitives in the color channels. The [88 equations](realize.log) cover two seeds and two pivots. Basis order uses second-coordinate powers for positive degrees and $(-1-d+i,-1-i)$ for a dual degree $-d-2$. Full coefficient lists are in [tensors.csv](tensors.csv). The [rank-zero existence certificate](mix155/README.md) uses an invertible six-by-six Jacobian modulo seven and Hensel lifting. The displayed finite truncation alone is not an exact rational solution.

## Stronger obstruction, including a jump of 12

**VERIFIED exploratory theorem.** For *any* such extension $0\to A\to E\to D\to0$ on a smooth tetraquadric, set $B'=\ker(E\to L_3)$. It has rank four. Then $\wedge^2 E/\wedge^2 B'=B'\otimes L_3$ is filtered by 13, 23, 34, 35. Each has empty ambient cohomology on **both** pages for every equation. Hence even when the 24-by-24 multiplication matrix for $F_{12}$ drops rank, all five-bars, including any putative down Higgs, come from $\wedge^2 B'$. Tens come from $A\subset B'$. Their trilinear lands in $\wedge^5 B'=0$. This covers arbitrary changes of the light doublet basis. On the generic open already $W$ of rank three suffices. For the up sector the tens from a repeated line wedge to zero, leaving only the two off-diagonal blocks and rank at most two for any up Higgs. The [empty-page checks and controls](jump.log) deliberately allow 12 to jump. New bundles outside the filtration are not covered.

**VERIFIED dimension-five channel.** For $QQQL$ and $u^cu^cd^ce^c$ the two-ten channel has trivial Wilson character and is exact in $\det A$. A primitive there wedges to zero with another ten. The complementary ten–five-bar source is exact inside $\wedge^3 B'$ since its graded lines are dual to the four acyclic pairs above. Wedging the two channels into $\wedge^5 B'$ gives zero. Changing a primitive by a closed term integrates to zero against an exact complementary source. See [exchange and field redefinitions](phys155/README.md). This is a statement about the classical holomorphic gauge interaction with the indicated light external states. **UNRESOLVED** Independent UV contact terms, nonperturbative effects, dimension-six exchange, soft breaking, canonical normalization and a physical rate.
