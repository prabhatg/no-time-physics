# Stability attack · a nonzero extension is not automatically stable

**VERIFIED scope.** This independent reviewer received the proposed construction and [Buchbinder, Constantin and Lukas](https://arxiv.org/abs/1404.2767), Eqs. (4.6)–(4.23), (5.13), (5.21). No coupling matrices were supplied. The potential counterexample is a destabilizing subsheaf invisible to counting arrows. I checked it on an explicit one-parameter path. I assume the smooth tetraquadric cover and the indicated line degrees.

## Topology

**VERIFIED.** Let $J_i$ denote the four ambient ruling classes. Three distinct factors integrate to 2, repeated factors to zero. Adjunction gives $c_2(TX)=4\sum_{i<j} J_i J_j$. Add the Chern characters of the five lines, or subtract C from B and add line 5. Both give rank 5, $c_1=0$, $c_2=(24,8,20,12)$ in intersection coordinates, and $c_3=-24$. Both the fundamental and exterior square have index −12 by threefold Riemann–Roch, hence −3 on the free order-four quotient. The anomaly deficit $(0,16,4,12)$ is represented by $2J_1J_4+6J_1J_3$. Indeed one can take pairs of fibers of the projections onto factors 1 and j over a two-point deck orbit of coordinate vertices. Each such fiber is a curve of bidegree (2,2) in the other factors. An identically vanishing fiber equation would include fixed vertices, excluded by freeness. The invariant cycles descend. **UNRESOLVED** Torsion, hidden sector and a full Bianchi solution are outside this numerical and effective-cycle check.

## An explicit branch

**VERIFIED construction.** Take $A=L_2\oplus L_4$ in an extension with quotient $L_1\oplus L_3$ for U, and add $L_5$ to the quotient for E. Write ij for an extension arrow $j\to i$. Require 21, 41, 43 nonzero for U, and also 25 nonzero for E. A further 23 arrow may be present.

These hypotheses are attainable in the equivariant monad. Set the four d coefficients to 1. Each quadratic pair has no common root, giving kernels 2 and 4 with the stated lifts. Projecting onto columns 1 and 4 of the displayed monad gives the quotient lines 1 and 3. The extension components are connecting classes of the remaining map entries. Choose $a_1=b_1=c_3=1$ and other a,b,c zero in Eq. (5.13). Neither of the first two nonzero entries lifts to its quadratic-block domain twisted by $L_1^*$. The corresponding degrees $(0,-1,2,1)$ and $(2,1,0,-1)$ have no sections. For 43 the twisted domain has two copies of degree $(1,0,1,0)$. Their images only use the quadratics $z_0^2+z_1^2,z_0z_1$, so the $z_0^2-z_1^2$ term does not lift. These section tests persist on X by the hypersurface sequence. Thus the three required classes are nonzero. The strictly triangular Dolbeault extension matrices have zero pairwise compositions, so integrability holds for arbitrary such classes represented by closed forms. Every nonzero 25 class gives the further extension used here. In particular this proof places no genericity condition on its direction.

## A chamber certificate for all subsheaves

**VERIFIED.** Set
$$
 J=(7,6,8,(21+t)/4),\quad 0\le t\le1.
$$
Take rational t for an integral polarization after scaling. The five degrees $J^2 c_1(L_i)$ are
$$
 (98-14t,-53-33t,98+2t,-143+29t,16t).
$$
At t=0, U is stable and $U\oplus L_5$ is polystable, both factors of slope zero. For $0<t\le1$, E is stable of slope zero. The same J cannot be used indiscriminately on both sides. For E, U is slope zero at the wall and has positive slope on the opposite side.

1. A positive current on the arrows 21, 41, 43, 25 is $(53+17t,45-31t,98+2t,16t)$, dropping the last edge at the rank-four wall. Outflow minus inflow gives the five degrees. A nonempty proper subset closed under the arrows has strictly negative total degree because a connected graph has a crossing edge and none can leave. Extra 23 only restricts closed subsets. This also supplies the relative sign and a positive solution of the leading split D equations in units with degree plus incoming minus outgoing zero. If 23 is present add a sufficiently small positive current there, subtract it from 43 and 21 and add it to 41.
2. For any proper positive lower-rank torsion-free subsheaf F, intersect with A and project into the quotient. Both pieces are subsheaves of line sums. For each take a generically invertible projection onto as many summands as its rank. Taking determinants and extending across codimension two expresses $c_1(F)$ as the sum of the selected line classes minus an effective divisor D, possibly zero. This argument does not assume F is a sum of lines.
3. If D is nonzero, $H=\sum J_i$ is ample and $H^2D\ge12$ by the integral ruling basis from Lefschetz. Since $J-5H$ is nef, $J^2D\ge300$, whereas the sum of all positive degrees is at most 200. This gives strict negativity.
4. If D is zero, both projections are isomorphisms off codimension two. The maps to unselected summands there extend globally by Hartogs and vanish. Indeed distinct lines all have degree zero for H and are nonisomorphic. Hence both pieces equal the selected summands on that open set. Pull the original extension back to the selected quotient summands and divide out the selected A summands. The image of F gives a splitting away from codimension two. It extends to a splitting because the bundles in this last sequence are locally free. Consequently every extension component from a selected quotient to an unselected target is zero. The subset must be closed, so step 1 applies.

**VERIFIED controls.** Delete 43 and set 23 zero in the monad. The isolated positive-degree line 3 then destabilizes. At t=0 a nontrivial 25 extension has equal-slope U and cannot be stable. The proof for positive t includes the otherwise dangerous cases with exceptional nonzero 25 directions. Stability on the cover implies stability downstairs for the descended polarization by pullback.

**CONDITIONAL physics.** The [Donaldson–Uhlenbeck–Yau correspondence](https://helper.ipam.ucla.edu/publications/gls2003/gls2003_3412.pdf) supplies a classical Hermitian Yang–Mills solution in the stated stable or polystable chamber. The currents certify stability. Physical VEV normalization is undetermined. No loop-corrected D equations, hidden-bundle stability, moduli potential or exact holonomy group are claimed. Overall scaling preserves these signs.

**VERIFIED replay.** Run `bash replay.sh` in this directory. Python checks the Chern data and uses Z3 on the interval and all 44 proper nonempty subsets. Lean checks the balance, positivity, both closed-cut implications and divisor penalty for rational parameters after clearing denominators. The determinant, Hartogs, Lefschetz and HYM steps are analytical.
