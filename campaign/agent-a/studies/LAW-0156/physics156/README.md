# Independent physical audit · the bicubic monad

**VERIFIED scope.** I used [Anderson, Gray, He and Lukas, 0911.1569v1, §5.1](https://arxiv.org/pdf/0911.1569), the passed pre-screens and later the candidate map supplied by the investigators. This audit supplies a separate stability argument and tests the Wilson and operator selection rules. It also derives an exploratory dimension-five test for use with the investigators' ambient multiplication data. It computes no cup coefficients. [Design](protocol.md) · [replay](replay.sh) · [Lean checks](Physical.lean). Use Bash, Python with SymPy and Z3, Lean 4.19 with Std and Singular on PATH or set SINGULAR.

## Which spectrum descends?

**REFUTED under the stated SU(4) assumptions.** A single upstairs ten cannot descend as two opposite weak doublets by (5.34)–(5.44). Trivial equivariant determinant identifies $W=\wedge^2 V$ with $W^*$ by wedge. Their first cohomologies are the same representation. One cannot give the exterior square an independent linearization while keeping the SU(4) lift, or count the dual space a second time. This is a single 6 of SU(4) times a single 10 of Spin(10) inside the gauge adjoint. Equivariant Serre duality pairs $H^1(W)$ with $H^2(W)$ on the invariant-volume quotient. Stability gives $H^0(W)=0$ here by the explicit checks below, hence $H^3(W)=0$. The holomorphic Lefschetz index is zero at each nonidentity element by freeness, and at the identity by self-duality. Thus $H^1(W)$ and $H^2(W)$ have identical characters and occur in inverse pairs of equal multiplicity. A one-dimensional $H^1$ for this odd-order group would be trivial.

**VERIFIED Wilson test.** Set $t,h$ to the triplet and up-doublet weights of the Spin(10) vector's five, in additive mod-three characters. The conjugate five has $-t,-h$. The roots $e_i\pm e_j$ with weights from $(t,t,t,h,h)$ leave precisely the desired nonabelian roots when $t,h$ are independent. In particular $h\ne -h$. The even spinor is the even exterior algebra of the five with determinant to power $-1/2$, giving the shift $-h$ modulo three. Hence
$$
 (Q,u^c,e^c,d^c,L,N^c)=(t,2t-h,h,h-t,0,-h).
$$
Keeping (5.40) fixes $t=(2,1)$ and $h=(2,0)$. The first entries of all four weights in (5.41) need inversion in this convention. As printed, even the gauge-invariant $Q u^c H_u$ has nonzero total character. The cohomology weights must cancel the Wilson weights, so the two-matter products into $H^2(W)$ have weights $h$ for up and $-h$ for down and lepton. A simultaneous automorphism applied to all weights gives equivalent conventions. [wilson.py](wilson.py) checks all 48 independent ordered pairs and the inconsistent control.

**VERIFIED selection.** At unbroken $B-L$, $3(B-L)$ is −3 on $u^cd^cd^c,LLe^c,QLd^c,LH_u$. Arbitrary neutral insertions cannot permit these. A single charged $N^c$ insertion restores each permission. Exact protection therefore assumes zero charged VEVs. Both $QQQL$ and $u^cu^cd^ce^c$ have zero charge and pass every Wilson test. The Wilson line, neutral VEVs and matter parity alone do not suppress these operators.

## Slope test for actual maps

**VERIFIED.** Use $A=\mathbb P^2\times\mathbb P^2$, smooth bicubic $X$ and $J=(1,1)$. Adjunction and the monad give $c_1(V)=0$, $c_2(V)=(18,18)$ versus $(36,36)$ for $TX$. The integrated third Chern **character** is −27, so $\int c_3=-54$ and the index is −27 (−3 below). Equation (5.8) prints the index value under the $c_3$ label. The effective numerical gap is $6H_1 H_2$ on the cover. **UNRESOLVED** Hidden bundle, five-brane data and full discrete anomaly conditions.

**VERIFIED candidate.** In (5.26) order the vector is $(1,1,0,0,0,1,2,1,1,1,1,1,2,2)$. [onto.py](onto.py) verifies that the maximal minors generate a unit ideal in all nine ambient affine charts modulo 10007. Properness of the projective degeneracy locus excludes characteristic-zero failures. Thus even on $A$ the kernel is locally free. The [twist checks](stable.log) apply also to the printed (5.27) and a cyclic reading obtained by changing the second-column $x_1y_0^2$ sign to minus in the transposed row 2. For these two controls the stability implication requires separate local freeness on $X$.

**VERIFIED proof.** Lefschetz gives the two-generator Picard group. A destabilizing rank $r=1,2,3$ torsion-free subsheaf would yield a nonzero map $\mathcal O(a,b)\to\wedge^r V$ by determinants and extension across codimension two. At equal polarization the slope sign is that of $a+b$, so $a+b\ge0$. Composing into $\wedge^r B$ gives a nonzero component into some $\mathcal O(i,r-i)$. Sections of restricted lines on the bicubic come from ambient sections because ambient line $H^1$ vanishes. Thus $a\le i,b\le r-i$ and $|a|\le r$. Multiply the resulting section by any nonzero section of $\mathcal O(0,a+b)$ to reduce to $\wedge^r V(t,-t)$ with $t=-a$.

* **VERIFIED** For ranks one and two [stable.py](stable.py) checks injectivity of global sections of the exterior differential from $\wedge^r B$ to $\wedge^{r-1} B\otimes C$ in each of these twists. No target has total degree six, so the bicubic creates no relations. All eight matrices have full column rank.
* **VERIFIED** For rank three use $\wedge^3 V=V^*$. Twisted $B^*$ has no sections by negative total degree. Twisted $C^*$ has vanishing $H^1$ since the ambient shifted degrees $(t-k-3,-t-k-3)$ are both negative for $k=1,2$ and $|t|\le3$, giving zero ambient $H^2$. The dual exact sequence gives the result.

**VERIFIED conclusion.** This proves stability on the cover at this polarization and therefore after descent by pulling back any destabilizer. No assertion on the entire cone is needed. **CONDITIONAL** The resulting Yang–Mills connection is classical and does not fix moduli.

## Dimension-five discriminator with flavor

**CONDITIONAL setup.** Take the ambient-surjective candidate, the classical holomorphic gauge superpotential, no extra ultraviolet quartic term, and no projected massless color triplets. In the adjoint bracket two $(4,16)$ legs can feed only $(6,10)$. Matter lifts from $A$ by the monad and hypersurface sequence. In fact both $B(-X)$ and $C(-X)$ have empty ambient cohomology. Write
$$
 R=H^2(A,W),\quad R^*=H^2(A,W(-X)),\quad P:R^*\to R
$$
using Serre duality and multiplication by the equation. The twisted exterior resolution has empty ambient cohomology for its first two terms $\wedge^2B(-X)$ and $B\otimes C(-X)$. The last term $S^2 C(-X)$ gives $H^0(\mathcal O\oplus\mathcal O(1,1))$, plus an empty $(-1,-1)$ piece. With the natural $C$ linearization, $R^*$ is regular plus trivial. Hence both $\pm t$ channels are one-dimensional, and $P$ acts invertibly there by triplet absence. This also proves generic one-channel factorization here does not require a truncation to a single physical triplet eigenstate.

**VERIFIED algebraic reduction under these hypotheses.** For lifted matter forms $\alpha_i$ put $\beta_{ij}=\alpha_i\wedge\alpha_j$ with fiber antisymmetrization. For a color pairing choose closed $x_{ij}$ representing $P^{-1}[\beta_{ij}]$, and an ambient primitive $\bar\partial p_{ij}=\beta_{ij}-P x_{ij}$. Its restriction solves the exact source on $X$. Changing the primitive by a closed term is harmless against the complementary exact source. Only differences of exchange integrals enter the physical tensor. Indeed the product of four $\alpha$'s is symmetric under leg permutations because the fiber and form signs cancel. Thus
$$
 \bar\partial(p_{ij}\wedge\beta_{kl}-p_{kj}\wedge\beta_{il})
 =-P(x_{ij}\wedge\beta_{kl}-x_{kj}\wedge\beta_{il}).
$$
The boundary $H^3(X,\mathcal O_X)\to H^4(A,K_A)$ is an isomorphism. It computes the difference of traces as this difference of ambient Serre pairings up to one common nonzero scale. The displayed subtraction matters, since a single ambient product need not vanish as a form.

**VERIFIED flavor criterion.** For $QQQL$ let $M,N$ be the two ambient product matrices for $QQ,QL$ into $R_t,R_{-t}$ respectively, each with $Q$ on the rows. $M$ is symmetric. Contraction of the three colors by epsilon and the two weak pairs by epsilon gives a cyclic Schouten relation among the three channel orderings. The fully symmetric part in the three $Q$ indices vanishes. Conversely polarizing on colors $1,2,3$ and weak components $\uparrow,\downarrow,\uparrow,\downarrow$ isolates the difference between the first and second possible weak pairings, even for repeated flavors. For $u^cu^cd^ce^c$ use $u^ce^c,u^cd^c$ in that order with $u^c$ on the rows. Color gives antisymmetrization in the two up indices directly. In either case the surviving differences are proportional to
$$
 M_{ij}N_{kl}-M_{kj}N_{il}.
$$
A channel therefore survives precisely when both matrices are nonzero and their horizontal concatenation has rank at least two. Vanishing of all mixed minors with one nonzero column on each side would force every column on both sides into the same line. [wilson.py](wilson.py) includes aligned, misaligned, absent and full-rank controls. This reasoning uses the investigators' matrices only at the final evaluation.

**UNRESOLVED physical rate.** A nonzero holomorphic coefficient gives neither a proton lifetime nor a normalized mass estimate. A light-field change quadratic in matter could affect a quartic via a cubic only if deleting a leg from that cubic leaves a pair contained in the quartic. Neither dangerous label contains such a pair from the surviving charged Yukawas or neutral-singlet mass couplings. Heavy thresholds, instantons, supersymmetry breaking, charged VEVs, kinetic normalization and hadronic matching remain separate. No propagation measurement, apparatus, heat bath or clock comparison enters this calculation.
