# From the four forms to a direct calculation on X

## Construction

**VERIFIED.** Start with [0911.1569 §5.1](https://arxiv.org/abs/0911.1569) and the [LAW-0156 conventions](../LAW-0156/proof.md). On $A=\mathbb P^2_x\times\mathbb P^2_y$ use simultaneous cyclic rotation and phases $x_i\mapsto\omega^i x_i,\ y_i\mapsto\omega^{-i} y_i$ with $\omega^2+\omega+1=0$. On the invariant bicubic $X=(P=0)$ take the kernel of

$$
f:B=\mathcal O(1,0)^3\oplus\mathcal O(0,1)^3\to C=\mathcal O(1,1)\oplus\mathcal O(2,2).
$$

**VERIFIED input.** In (5.26) order the vector is $(1,1,0,0,0,1,2,1,0,1,1,1,2,2)$. The first and fourth columns are

$$
(y_0,\ x_2y_1^2+2x_1y_2^2+x_0y_1y_2)^T,\quad
(x_0,\ x_0x_1y_1+x_0x_2y_2+x_1x_2y_0+2x_2^2y_1+2x_1^2y_2)^T .
$$

Rotate each by 0,2,1. The coefficient of $x_0^2y_0$ dropped from one to zero. At $(e_0,e_0)$ the entire second row now vanishes, as it does at its translates. This is the $c_1=d_1=0$ test. Both entries equal to one also produce a rank defect, but the lepton block then has rank two for the specified embedding. [Two-prime screen](screen.log) · [exact check](census.log).

**VERIFIED shape.** Use [bench.py](bench.py) sym() order, lexicographically first sorted index list per orbit with x indices 0–2, y indices 3–5 and phase zero. The same coefficient goes to each distinct translate once. The normal and two tested equation vectors are

$$
\begin{aligned}
n={}&(150133,-43394,12368,-33412,36910,51424,24608,13784,-16066,2426,-61374,-17390),\\
w={}&(-1288180,300266,900798,1201064,600532,1351197,300266,600532,-1651463,150133,-1351197,-1050931),\\
w'={}&(-2,-1,1,1,1,2,2,2,0,0,-1,0).
\end{aligned}
$$

**VERIFIED.** Both solve $n\cdot w=0$. For the main equation the last eleven entries are inherited from LAW-0156 times 150133 and the first was solved for. The rival shape came from the mathematical review. Moving the first coefficient by $s$ changes the constraint by $150133s$. This describes a local jump condition. Further specializations can introduce unwanted light modes.

## Why this particular locus

**VERIFIED retrospective trace test.** For the old ambient bundle the four linear forms are traces of $P U_\chi U_{-\chi}$ in the fourth power of the second slot of C. Here $U$ denotes a bilinear cyclic eigenvector, with character digits giving shift and phase. In the invariant quadratic space the four products are a basis. The difference of the two invariant column contractions $K=\sum x_iG_i-\sum y_iD_i$ is a relation, with $G_i,D_i$ indexed by first entries $y_i,x_i$. At a diagonal vertex only the product for 10 survives. Thus $c_1=d_1$ turns off precisely its coefficient in K for the chosen maps. This singles out 10 as the color direction. We took the nonparallel 01 as weak. The protocol used vertex evaluation first. The full four-form computation followed Agent B's request.

**VERIFIED.** In order 01,10,11,12 the new coefficients of $3K$ are $(-3,0,-5-4\omega,-1+4\omega)$. [trace.py](trace.py) checks the relation in the 91-coordinate twisted determinant quotient. Its invariant dual now evaluates at the diagonal orbit. The formal four-row map has rank one, down from three. Only the 10 row survives, giving $3w_0$. **REFUTED** Reading the other three zeros as a physical nine-mode jump. The ambient bundle hypothesis has failed. The twisted trace no longer identifies all dual spaces. We use the actual quotient on X to choose the weak stratum.

## Checks on the physical hypersurface

**VERIFIED.** [geometry.py](geometry.py) checks all nine charts using Singular. The singular locus and the common zero of P with the maximal minors are empty. The ambient rank defects have length one on each equal-index chart and zero on the other six. The three rational sections account for all defects. Properness and upper semicontinuity of the projective fibers lift the emptiness and length bounds to characteristic zero. For freeness, the nine coordinate pairs and 27 eigenline pairs for the other three cyclic subgroups avoid P. Main primes 10009 and 10039, second shape 10009. [Log](geometry.log).

**VERIFIED.** The first row gives the lifts on B. The two projective phase commutators cancel and the determinant is equivariantly trivial. At equal polarization $c_1(V)=0$, $c_2(V)=(18,18)$ against $(36,36)$ for TX, with effective numerical difference $6H_xH_y$, $\int c_3=-54$ and index −27 upstairs, −3 downstairs. [stable.py](stable.py) repeats the determinant stability test at the changed map. A destabilizer of rank r would supply a determinant line $(a,b)$ with $a+b\ge0$ mapping to a component $(i,r-i)$ of $\wedge^r B$. Hence $|a|\le r$. Multiplication by a section of $(0,a+b)$ gives a nonzero section of $\wedge^r V(-a,a)$. For ranks one and two all eight tested section maps are injective. For rank three dualize. The twists of $B^*$ have no sections and $H^1(C^*(t,-t))=0$ for $|t|\le3$ by restriction and the product formula. [Slope log](stable.log). **UNRESOLVED** Hidden sector, global discrete consistency and moduli stabilization.

**VERIFIED.** With $W=\wedge^2V$, the positive terms of the exterior resolutions are acyclic in higher degrees on X by the hypersurface sequence. Thus families are $H^0(C)/fH^0(B)$ and pair outputs are $H^0(S^2C)/fH^0(B\otimes C)$ on X. Multiplication of two family representatives is symmetric. [pairing.py](pairing.py) uses exact cyclotomic orbit quotients. The first space has dimension 27 with multiplicity three at each character. The second has 361 ambient slots, 351 independent monad relations and eight further independent equation relations. [lift.py](lift.py) obtains n by projecting P times the two opposite off-diagonal cyclic bilinears into the ambient quotient. Only 01 and 02 survive on X. Serre duality gives the opposite Higgs modes. The exact [Dirac entries](dirac.csv) are $a+b\omega$ in the free-column bases of pairing.family, normalized by first nonzero dual coordinate. [wilson.csv](wilson.csv) lists all projections. For absent weak outputs its ranks are ambient diagnostics only.

**VERIFIED convention.** For $t=10,h=01$ the *Wilson* weights in the protocol are $(t,-t-h,h-t,0,h,-h)$ for $(Q,u,d,L,e,N)$. The cohomology weights are their negatives. A preliminary modular screen also tried the simultaneous inverse choice. It interchanges the trial-one rank loss from Le to LN. All retained tables use the stated signs. [Physical audit](physical.md) · [direct quartics](flavor.md).
