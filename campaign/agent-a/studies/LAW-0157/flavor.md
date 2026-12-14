# Why one operator survives

## Recover the term lost by naive factorization

**VERIFIED calculation.** Use the graded exterior powers of $[B\to C]$, with B in degree zero. The sector of degree k in power p is $\wedge^{p-k}B\otimes S^k C$. On X it resolves $\wedge^p V$ multiplicatively. Termwise higher cohomology vanishes for the powers used. In particular degree three of power four computes the determinant trace on cycles. For external representatives a,b,c,d take
$$
m=A_{ab}\,cd-A_{ad}\,cb,\qquad \partial A_{ab}=ab,\quad \partial A_{ad}=ad.
$$
**VERIFIED.** Its differential vanishes by commutativity. This is the crossed exchange in the classical cubic gauge action, up to common sign and normalization. Differentiating a product of two primitives allows the other choice of pair. Primitive changes are immaterial since $H^1(W)$ has no color mode. Replacing a family by a boundary gives a boundary by the product rule. Equivariant lifts may be obtained by averaging. The weak and color signs are given in [physical.md](physical.md). The direct calculation only needs a resolution on X.

**VERIFIED key simplification.** For color $t=10$, before imposing P, the pair quotients at $\pm t$ each have dimension one. They are detected by evaluation of $C_1^2$ at $p=(e_0,e_0)$, where $C_1$ denotes the second line. Evaluation annihilates relations and is nonzero on the cyclic projection of $x_0^4y_0^4$. The family evaluations are covectors $\alpha$ on Q and $\beta$ on L. The u,d,e,N representatives vanish in that slot by nonzero phase. Thus every required right-handed pair, and every QQ or QL pair with first leg in $E=\ker\alpha$, admits an ambient primitive. For each independent QQQL difference take the first repeated leg in E. Such wedges span $\wedge^2 Q$. Consequently m can be formed **before** restriction for these entries, even though the complementary products need not be boundaries there.

**VERIFIED rank certificate.** In the invariant ambient determinant complex, the middle space $B\otimes S^3C$ has 1374 coordinates. The adjacent ranks are at least 843 and 530 by [dimension.py](dimension.py) at both primes. Since consecutive maps compose to zero, the middle cohomology has dimension at most one over characteristic zero. These are ranks of a polynomial complex. We make no ambient bundle assumption.

**VERIFIED detector.** Evaluate the first column of B times $C_1^3$ at p, after invariant projection. Every incoming boundary has zero there because it contains a second-row entry of f. The corresponding primitive coordinate in $B\otimes C$ is well-defined for any solution of the ambient pair equation. [residue.py](residue.py) tags this coordinate during rational elimination. All dependent relation rows reduce with zero tag, so the answer agrees with an equivariant lift. Products of the selected homogeneous lifts have total character zero. On m this functional is
$$
D_{ik;jl}=M_{ij}\alpha_k\beta_l-N_{il}\alpha_k\alpha_j,\qquad i\in E,
$$
where M and N are the tagged primitives of $Q_i Q_j$ and $Q_i L_l$. The same formula with the complementary evaluations zero applies to uude and uddN. For $i,k\in E$ it vanishes identically.

**VERIFIED nonvanishing and transfer.** Use cyclic sums of $x_0^2y_1y_2,\ x_0x_1y_0y_1,\ x_0^2y_0^2$ in the second slot for Q and L, with rotation j multiplied by $\omega^{-aj}$ for shift character a equal to 2 and 0 respectively. Both evaluations are $(0,0,1)$. The first two columns of M and N have nonzero determinants
$$
-\frac{4896}{155527}-\frac{14368}{1399743}\omega,\qquad
-\frac{1568}{1399743}-\frac{448}{48267}\omega.
$$
Thus there is a nonzero detected cycle. The dimension bound makes the detector injective on invariant cohomology. This proves both right-handed zeros over characteristic zero. It also gives the full QQQL tensor up to one scalar. [Exact values](residue.log) · [Lean minors](Flavor.lean).

**VERIFIED independently of that detector.** [direct.py](direct.py) solves for primitives on X including P multiples. The invariant determinant relations on X have rank 933. Indeed the last space has 440 invariant slots after P, $H^4(X,\det V)=0$ and $H^3(X,\det V)$ has dimension one. Thus $1374-440-1=933$. The modular rank attains this value. One nonzero residual therefore proves that restriction of the detected class is nonzero in characteristic zero. Pair primitives also lift since the rank of the relations is 359 over both fields and in characteristic zero. The relevant character blocks have no cokernel. The family representatives lift by averaging, and any full modular basis remains independent. The exact tensor agrees up to one nonzero factor with every projected entry at two primes for the main shape and one for the rival shape. [Direct residues](direct.csv) · [log](direct.log). The LAW-0156 control gives three full ranks.

**VERIFIED census.** [choices.py](choices.py) evaluates one quotient coordinate by transposed elimination. Each block has rows $ik=01,02,12$ and columns $jl=00,\ldots,22$. For the eight choices with a nonzero second component of t, the modular 3-by-3 minors certify full ranks. When $t=20$ conjugate the QQ calculation, since the data are rational and L is trivial. The nonzero phases of u,d,e,N still force the two zeros for either weak orientation. [All residues](choices.csv) · [56 Lean minor checks](Tests.lean). This census fixes the map and main P. The determinant tests are independent of a choice of flavor basis. Counts of individual nonzero entries are basis dependent.

## A test against flavor mixing

**VERIFIED theorem.** Let U be the two-plane of repeated Q legs and J any two-plane for the third Q. Leave L unrestricted. The restriction to $\wedge^2 U\otimes J\otimes L$ is zero **if and only if** $U=E$. Indeed contract a generator of $\wedge^2 U$ with $\alpha$ to obtain $g\in E$ up to sign. For $U\ne E$, g is nonzero. The contracted matrix is
$$
A_g(j,l)=M(g,j)\beta(l)-\alpha(j)N(g,l).
$$
Testing $l\in\ker\beta$ forces $J\subset E$ since N restricted to $E\times\ker\beta$ is nonsingular. Then $J=E$. Taking $\beta(l)=1$ contradicts nonsingularity of M on E. The reverse implication follows from $g=0$. [Lean uniquePlane](Flavor.lean) checks the implication with the nondegeneracy and equal-dimension steps supplied.

**CONDITIONAL physical implication.** Assume a common positive metric for Q, three unitary families with distinct heavy directions, and no further threshold or flavor rotations between this test and the mass basis. Suppressing both up/up/down/e and down/down/up/ν on their full two-light-family subspaces forces $U_u=E=U_d$. Then $|V_{tb}|=1$ and $V_{ub}=V_{cb}=0$. The [PDG CKM review, §12.2.5](https://pdg.lbl.gov/2025/reviews/rpp2024-rev-ckm-matrix.pdf) quotes $|V_{cb}|=0.0411\pm0.0012$. The exact two-plane suppression fails this comparison if imposed at that scale. This does not exclude a small individual decay amplitude. For example, choosing only the down plane equal to E cancels that repeated-leg orientation, while two identical up legs have zero wedge automatically.

**VERIFIED quantitative extension.** In orthonormal bases adapted to E and $\ker\beta$ absorb the evaluation norms into M,N so both covectors have unit length. Write D for the full wedge tensor, and $M_0,N_0$ for the restricted two-by-two blocks. For a unit wedge the length of g equals the operator distance of the projectors onto U and E. The matrix $A_g$ has a zero two-by-two corner. Its two nonzero singular values, when $g\ne0$, have product $\|M_0(g,-)\|\|N_0(g,-)\|$ by the sum of squared minors. The larger is at most $\|D\|_F\|g\|$. Restriction to any J retains at least the smaller in operator norm, by dimension. Since each least singular value of the two square blocks is bounded below by absolute determinant divided by Frobenius norm, we obtain
$$
\frac{\max(\|D_{uud}\|_F,\|D_{ddu}\|_F)}{\|D\|_F}
\ \ge\ \frac{|\det M_0\det N_0|}{\|M_0\|_F\|N_0\|_F\|D\|_F^2}
\frac{|V_{cb}|}{2}.
$$
Here the restricted norms use one unit repeated wedge, the opposite light plane and all L. The last step uses the projector triangle inequality and $\|P_u-P_d\|=\sqrt{1-|V_{tb}|^2}\ge|V_{cb}|$.

**CONDITIONAL illustration.** Declaring the polynomial bases orthonormal gives a prefactor 0.00981677 and a relative lower bound 0.000201735 at the quoted central mixing. [Exact squared prefactor](bound.log). The physical metrics can alter this number. **UNRESOLVED** The geometrically normalized coefficient and its projection onto kinematically accessible hadrons.
