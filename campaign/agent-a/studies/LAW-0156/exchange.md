# A relation between massless sectors and a test of color exchange

## Four potential jumps with at most three independent conditions

**VERIFIED exploratory result.** Work in the [bicubic setup](proof.md). Impose ambient surjectivity, injectivity on $H^0(B)$, nonzero first-row coefficients $a,b$ and the given lifts. In this section $V$ and $W$ also denote ambient bundles. Put
$$
R=H^2(A,W),\quad D=H^2(A,W(-3,-3))=R^* .
$$
The twisted exterior-square complex has empty first two terms in cohomology. Its last term gives $D=H^0(\mathcal O\oplus\mathcal O(1,1))$. Thus $D$ is a regular representation plus one trivial mode. The untwisted exterior complex has no higher term cohomology, so $H^3(A,W)=0$. Restriction identifies $H^2(X,W|_X)$ with the cokernel of multiplication $P:D\to R$. This map is symmetric by the degree-two wedge and duality.

**VERIFIED.** Use symbols $C_0,C_1$ for the two summands in order. In $D$ the constant has slot $C_0C_1$, while a bilinear has slot $C_1^2$. Write $U_\chi$ for an eigenbasis of bilinears of degree $(1,1)$, obtained as a cyclic orbit sum with phases $\omega^{-aj}$ for $\chi=ab$. For each opposite nontrivial pair the multiplication map has one scalar
$$
m_\chi(P)=\operatorname{Tr}_A(P\,U_\chi U_{-\chi} C_1^4).
$$
This trace takes values in $H^4(K_A)$ via the twisted determinant resolution, once a volume basis is chosen. Each $m$ is linear in the 12 shape coefficients. In [planes.csv](planes.csv) the normals are scaled to first entry one. The four unscaled masses have a common normalization in [trace.py](trace.py). The distinction matters when comparing their coefficients.

**VERIFIED proof of the bound.** The four invariant products $U_\chi U_{-\chi}$ for $\chi=01,10,11,12$ form a basis of invariant $(2,2)$ polynomials. Orbit counting gives four, and [direct reduction](trace.log) gives rank four. Let $G_i,D_i$ denote the second-row monad entries under $a y_i,b x_i$. Two invariant sections of $B$ map to $(a U_{00},G)$ and $(b U_{00},D')$ with $G=\sum x_iG_i,\ D'=\sum y_iD_i$. Hence
$$
K=bG-aD'
$$
is a nonzero invariant quadratic of bidegree $(2,2)$ in the second summand. Otherwise the nonzero combination of those sections would lie in the kernel on global sections. Multiplying its image by $P C_1^3$ gives a relation in the twisted determinant quotient. Consequently $\operatorname{Tr}_A(P K C_1^4)=0$ for every $P$. Expanding $K$ in the four products gives the asserted dependence. The initial expectation of four independent conditions was **REFUTED**. The rank bound also holds on other maps satisfying these hypotheses. Equality and the support of the dependence need additional checks.

**VERIFIED specific map.** In order 01,10,11,12 the relation coefficients, multiplied by three, are
$$
(-4,\ -3,\ -5-5\omega,\ 5\omega).
$$
All are nonzero and the four linear forms have rank three. Thus if three vanish, all four vanish. The trivial block gains a kernel too. Its bilinear–bilinear entry vanishes since $U_{00}^2$ is invariant and in the span of the four products. Its mixed entry vanishes by multiplying the first section relation $(a U_{00},G)$ by $P C_1^3$ and using the vanishing for $G$. The two-by-two block therefore has rank at most one. In particular the combined jump has at least nine upstairs modes, of which at least one has trivial **deck character**. This is not a gauge singlet assertion.

| Independent shape equations imposed | Verified $h^2(X,W)$ | Interpretation |
|---:|---:|---|
| 0 | 0 | Generic shape at this map |
| 1 | 2 | Precisely the desired weak pair for the chosen Wilson action |
| 2 | 4 | Two opposite pairs |
| 3 | 9 | Four opposite pairs and one trivial mode |

**VERIFIED examples.** The [stratum log](strata.log) supplies the last three equation vectors with good reduction, besides the main witness. The [linear Z3 check](attack.log) finds the other patterns possible as linear constraints only. No assertion of smoothness for every pattern. In particular a transverse variation $w_0\mapsto w_0+s$ shifts the normalized integer weak condition by $578686s$. This is a holomorphic tuning condition, without dynamical selection.

## Color exchange when the triplets are absent

**VERIFIED algebra.** Suppose the two opposite weak characters occur and both color characters are absent on $X$. For a color weight $t$ the ambient spaces $R_{\pm t},D_{\pm t}$ are one-dimensional. The maps $P$ there are invertible. Represent a matter pair by an ambient product $\beta_{ij}$. Choose $x_{ij}$ in the twisted complex representing the inverse image of its class under $P$, and a primitive with differential $\beta_{ij}-P x_{ij}$. Restricted to $X$, this solves the pair equation. In the difference of two channels the ordinary fourfold products cancel by symmetry. The connecting map to $H^4(K_A)$ gives precisely the difference of pairings with $x$. This proves single-channel factorization without approximating a tower by one physical particle. See the [Dolbeault derivation and gauge contractions](physics156/README.md) and the [direct resolution calculation](math156/README.md).

**VERIFIED coefficient test.** With the common species on rows set $(M,N)=(QQ,QL)$ or $(ue,ud)$. Apart from the common nonzero trace and inverse color factor, the two physical differences in their respective conventions are
$$
D_{ik;jl}=M_{ij}N_{kl}-M_{kj}N_{il},\quad i<k .
$$
Antisymmetry and the weak Schouten relation have already been applied. The two $3\times 9$ arrays in [exchange.csv](exchange.csv) both have rank three. In this basis all 27 entries per array are nonzero. In a different basis the [two modular reductions](math156/quartic.log) give nonzero residues 2563 and 4216 modulo 10009, agreeing on the ratio. The two modular methods share a primitive solver. The separate exact calculation uses an invariant 154-by-91 relation matrix of rank 90 and computes the common trace on the one-dimensional quotient.

**VERIFIED stronger test.** For the chosen monad, every ordered product with nonzero output character has rank three. There are $8\times9=72$ such tests. Invertible matrices preserve rank under redefinition. Every independent ordered choice of weak and color character uses these blocks. For the fixed equation, [12 of 48 choices](wilson.csv) give the desired pair without colored partners. For any smooth free invariant equation at this map with that spectrum, the same cubic ranks and the same nonvanishing exchange follow. Only the latter's scalar factor depends on the invertible triplet equation in this basis. The two-plane result below also follows on the open set of maps where these determinants stay nonzero.

**VERIFIED flavor obstruction.** Let the two identical external legs range in any two-dimensional family plane. The third quark ranges in any two-dimensional plane as well, and the lepton is unrestricted. In bases adapted to these planes the restricted $M$ has a nonzero entry, since an invertible three-by-three matrix cannot have a zero two-by-two block. For uude take the unrestricted lepton factor as $N$ by interchanging the two factors. The two relevant rows of $N$ are independent. If all differences vanished, one nonzero column of the restricted $M$ would supply a dependence between those rows, a contradiction. The operator cannot be confined entirely to one heavy family by changing basis. This does not select a particular proton matrix element. [Lean](Jump.lean) and [Z3](attack.py) test the implications and aligned controls.

**CONDITIONAL physical meaning.** This is the classical holomorphic gauge superpotential, with unbroken $B-L$, the standard spinor–spinor–vector vertex, the indicated field content and no independent cancelling ultraviolet term. The chosen light-field quartic labels cannot be obtained by substituting a quadratic shift into an allowed light cubic. **UNRESOLVED** Canonical normalization, extra sectors, stabilization, possible further suppression, running, superpartner dressing and hadronic matching. A nonzero tensor is not a measured rate.
