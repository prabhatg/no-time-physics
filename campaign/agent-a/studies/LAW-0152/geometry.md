# The finite-mass finalist · tetraquadric 7862, order four, symmetry 5, model 17

**VERIFIED scope.** One distinct spectrum appears in [four records](finite.csv). They differ in the catalog's designated Higgs labels. We use row 246, where the two labels feed the correct sectors separately. No model passes the exact-kernel screen. This separate [finite-mass test](finite.md) concerns the one candidate that can have nonzero light overlaps at positive mass. The [independent attack](independent/README.md) allows all three lepton directions. Its overlap bound holds even for mixed positive kinetic matrices.

## A protected up Higgs

**VERIFIED in local bundle geometry.** Write $V_0=W_0\oplus B$, with $W_0=L_1\oplus L_2\oplus L_5$ and $B=L_3\oplus L_4$. The line degrees in order are
$$
(1,0,-3,0),\ (1,-2,3,0),\ (0,0,1,-1),\ (0,0,1,-1),\ (-2,2,-2,2).
$$
The tetraquadric is the invariant hypersurface of degree $(2,2,2,2)$ in four projective lines. The two generators simultaneously negate the second coordinate and simultaneously swap the two coordinates on every line, respectively. All five total degrees are even, so the lifts commute. The equivariant labels are trivial. The Wilson doublet character is 01, color 00.

**VERIFIED.** [tetra.py](tetra.py) computes the hypersurface sequence using Laurent monomials on each line. In degree $d\ge0$ use nonnegative exponents, and in degree $d\le-2$ strictly negative exponents. A swap on a first-cohomology factor introduces a minus sign from interchanging the Čech charts. In each character, the sole possible differential is multiplication by the equation from the term shifted by $(-2,-2,-2,-2)$. Its matrices reach maximal rank over the rationals in two deterministic tests. The output gives every $h^0,h^1,h^2,h^3$ in character order 00,01,10,11. See [log](tetra.log).

**VERIFIED generic scope.** Coefficients come from SHA-256 of seed and invariant monomial orbit number, first two bytes little endian modulo 41 minus 20. An initial seed allowed a coordinate fixed point because of a zero coefficient. It failed before scoring products. Replace every zero by one and test all three sets of sixteen fixed points. Smoothness of these two seeds is untested. The invariant system is basepoint free since at each point a nonzero section of degree $(1,1,1,1)$ has some nonvanishing character component whose square is invariant. Bertini and the fixed-point test give a smooth free open set. Maximal minors give open-set results, including nonzero product minors where the cohomology dimensions are constant. Nearby invariant shapes are polynomial. Indeed $H^1(T_{\rm amb}|_X)=0$ by restricting each degree-two tangent summand using the hypersurface sequence. Thus the normal sequence and averaging suffice.

**VERIFIED.** The indexed projections give one $T_1$, two $T_2$, three $F_{15}$ and pairs 12,34. The nonzero invariant singlet multiplicities are $3,1,3,3,9,3,3,12$ for $12,21,13,14,51,23,24,25$. Crucially,
$$
H^1(V_0^*\otimes B)=0,\qquad H^0(B)=H^1(B)=0.
$$
These are cover vanishings. They follow directly from the empty or degree-two-only pages for the arrows from 1,2,5 to 3,4 and $H^1(\mathcal O_X)=0$ on the repeated block.

**VERIFIED.** Extend $B$ by its ambient presentation. The split projection $V_0\to B$ lifts over every small extension because its section obstruction is the first group above. Average the lift. Surjectivity persists by Nakayama. In an analytic family the same follows by cohomology and base change and compactness. Therefore every sufficiently small such bundle deformation fits into $0\to W\to V\to B\to0$. In particular every ten lifts from $H^1(W)$. The map $\det B^*\hookrightarrow\wedge^2 V^*$ induces an injection on $H^1$ because the quotient has zero $H^0$ at the split point by Serre duality and the computed $h^3$ of all other pair bundles. Upper semicontinuity preserves this zero. The odd $H^1(\det B^*)$ is one-dimensional and remains so by the same hypersurface calculation.

**VERIFIED.** The composite $\wedge^2 W\to\wedge^2 V\to\det B$ vanishes as a bundle map. Consequently the surviving up doublet from $\det B^*$ pairs to zero with **every** pair of tens. This proof includes nearby integrable bundle deformations requiring additional cochains. It does not require the subbundle $W$ to split.

**CONDITIONAL physical result.** In the classical cohomological mass and Yukawa description, there is always a massless up Higgs. If only one pair remains massless it has zero up Yukawas. Keeping two violates the single-pair target. A small positive supersymmetric mass for both pairs, allowed by the charge-only screen with tuning, is impossible locally in this model. Additional superpotentials or supersymmetry breaking could change this. The proof is local at generic smooth members and does not cover remote jumping loci.

## Actual products and vacuum equations

**VERIFIED at the split locus.** No Yukawa coefficient was fit. For a triple with one shifted factor take the product at total exponents $(-1,\ldots,-1)$, up to a common orientation. With none shifted the restriction factors through $H^3(\mathcal O_{\rm amb})=0$. Thus the charge-permitted $T_1 T_2 U_{12}$ has **zero** cup product. The $T_2 F_{15} H_{34}$ product has one shifted factor, $F_{15}$. With the zero $T_1$ row omitted, the quark and lepton matrices in these bases are
$$
Y_d=\begin{pmatrix}0&2&0\\0&0&2\end{pmatrix},\qquad
Y_e^{\,T}=\begin{pmatrix}0&-2&0\\0&0&-2\end{pmatrix}.
$$
Both have rank two. Overall signs and singular values in unnormalized bases have no direct physical meaning. The invariant singlet cubic is $S_{12} S_{51} S_{25}$ with [291 nonzero coordinates](singlet.csv) in seed 1 and flattening ranks 3,9,12. Kernel vectors use integer clearing of denominators, so large entries are basis dependent. The reversed-arrow bilinear $S_{12}S_{21}$ is absent as a mass at the split point by construction of the zero modes.

**VERIFIED.** For $U_{12}\,S_{25}\,F_{15}$ two factors have shifted representatives. The correction to $S_{25}$ cannot contribute, since the other two uncorrected factors each have first-line Čech degree one. Multiply the shifted $F_{15}$ by the equation, take the primitive along the first line where the resulting degree is $-1$, and take the top residue with the other factors. The two ordered patch evaluations agree. The [12 by 3 tensor](mix.csv) has rank three. The second specialization has the same rank. A generic nonzero $S_{25}$ therefore pairs $U_{12}$ with one combination of the original lepton doublets. This bilinear is a separate lepton-number concern. The charge test for $TFF$ alone cannot guarantee a conserved matter parity.

**VERIFIED visible F test.** With all other fields zero, $S_{25}$ is an extension $0\to L_2\to E_{25}\to L_5\to0$. Its single arrow squares to zero. The cubic gradients vanish. More generally no available singlet has the opposite charge or a negative integer multiple, so no pure holomorphic singlet derivative can survive on this ray at positive order. The same charge argument removes shape derivatives of terms with only these insertions. This assumes no independent shape superpotential. One nonzero mixing row raises the mass rank to one. The protected injection prevents rank two.

**VERIFIED leading D test.** With $\kappa=12\sum_{i<j<k}t_it_jt_k$, use $\mu_a=L_a\cdot\nabla\kappa/3$. The slopes vanish at $t=(a,a,1,1)$ with $a=(\sqrt7-2)/3$. In the convention $\mu+(e_2-e_5)u=0$ absorb common metric and volume factors into $u>0$. The Jacobian minor in the first three coordinates is $(7168-2048\sqrt7)/3$. Its inverse gives the tangent $(1/32-\sqrt7/224,-1/32-\sqrt7/224,0,0)$. Thus small positive $u$ has a local solution by the implicit function theorem and $\mu_2<0$. The repeated summands 3,4 give an enhanced $SU(2)$, under which $S_{25}$ is neutral. The corresponding traceless moments vanish. This extra gauge factor remains on this branch. **UNRESOLVED** Full stability, hidden sector, higher Kähler corrections, fluxes and supersymmetry breaking. This ray is reducible.

## Running with the calculated spectrum

**CONDITIONAL.** The split theory has three net families and two Higgs pairs. After one doublet threshold the negative doublets are two original lepton combinations and the 12 and 34 doublets. Three carry the family count and one balances the surviving up Higgs. No colored family is removed. At one loop, the extra gauge sector and SM singlets carry zero SM indices. With GUT hypercharge normalization and $d\alpha_i^{-1}/d\ln\mu=-b_i/(2\pi)$ the coefficients are $(41/10,-19/6,-7)$ below a common superpartner threshold, $(36/5,2,-3)$ above it with two pairs, and $(33/5,1,-3)$ with one. See the [running inputs](finite.md), [Feruglio exercise 3](https://www.ggi.infn.it/ggilectures/ggilectures2015/Feruglio_Lecture_Notes/feruglionotes.pdf) and [computed values](physical.log).

| CONDITIONAL scenario above 1 TeV | $\alpha_1=\alpha_2$ scale, GeV | $\alpha_3^{-1}-\alpha_1^{-1}$ there |
|---|---:|---:|
| One pair throughout | $1.03\,10^{16}$ | −0.541 |
| Two throughout | $1.03\,10^{17}$ | 6.062 |
| Two until 14.08 TeV, then one | $1.25\,10^{16}$ | 0 by construction |

**CONDITIONAL.** Solving the two linear differences gives the last threshold and common inverse coupling 25.54. Moving the assumed superpartner scale from 0.5 to 5 TeV moves the required extra threshold from 3.39 to 385 TeV. The input couplings are rounded scenario values. No statistical errors, finite matching, two-loop effects or string thresholds were included. The crossing is a consistency requirement, not a mass prediction. It does not fix the wrong Yukawa texture.
