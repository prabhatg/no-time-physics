# Independent physical attack on the 0111 charged mechanism

**VERIFIED in the resolved bundle equations.** At fixed 0111 allow an arbitrary first-order Standard Model singlet alignment of L and C, no first-order bundle singlets and arbitrary invariant second-order bundle singlets. After imposing charged and neutral bundle flatness through cubic order in the common amplitude, the induced holomorphic mass maps at order two have ranks at most **three apiece** for Q doublets and up antiquarks. A finite jet attains both bounds. The two historical alignments also admit formal fixed-shape branches on which **both ranks vanish to all orders**. This last statement is an existence result for particular branches.

**CONDITIONAL physical interpretation.** This is a classical visible-bundle test. Assume the heterotic holomorphic gauge equations, no extra superpotential, the inherited Wilson action, and the standard regular embedding in E8. Keep external geometry fixed. Complex-structure F equations are separate. These results give neither a stabilized vacuum nor a universal bound with moving shape, extra first-order singlets or other matter.

## Gauge dictionary

**CONDITIONAL.** Follow the historical [alignment conventions](https://github.com/prabhatg/no-time-physics/blob/f38b870aacf4cf6aa42b7d45fab73bfc4e6d229c/campaign/agent-a/studies/LAW-0147/charged.md) with global zero-based flavors and one-based gauge indices. Use only row 3 of L and column 3 of its independent conjugate multiplet C. The two allowed R indices are 3 and 2. Write their values as rows $l_i$ and columns $c_j$ of length two. Thus $I_{ij}=l_i c_j$. The backgrounds select a regular structure $SU(5)$ block. One way to see closure is to take the bundle $SU(3)$, right $SU(2)$ on the occupied plane, one diagonal generator, and the two off-diagonal blocks $(3,\bar2)+(\bar3,2)$. The two same-sign charged brackets vanish by the repeated L index. Opposite roots give the diagonal blocks. Equivalently, in the simply-laced root system concatenate the two bundle simple roots, one linking root from the bifundamental, and the occupied right simple root to obtain $A_4$. Use the matrix units of this block to normalize the charged fields.

**CONDITIONAL.** The holomorphic calculation then uses
$$
E=V\oplus\mathcal O^2,\qquad V=TX.
$$
Deform its differential by the off-diagonal charged fields. The identity in $\operatorname{End} E$ has no degree-one or degree-two cohomology on X. Using GL instead of SL introduces no determinant modulus or trace obstruction. In particular the bottom matrix block must be retained even though its degree-two sources admit primitives. In the $SU(5)\times SU(5)$ branching of 248 the pair $(5,10)$ and its conjugate give Q and up via $H^1(E)$ and $H^2(E)$, with the color-center Wilson projections 2 and 1, respectively. The down sector uses an exterior power and is **not** described by this mass map. For context see [hep-th/0512149](https://arxiv.org/abs/hep-th/0512149) and [1202.1757](https://arxiv.org/abs/1202.1757) on the structure and Wilson-line construction. The cochain calculation is specific to this test.

## Induced four-field tensor

**VERIFIED.** [block.py](block.py) shares the archived ambient algebra, ordered cup, primitive convention and the original trilinear table. This is a separate derivation of the charged transfer, with shared geometric inputs. Use a dual monad by reversing Hom source and target. Serre-normalize representatives $B_j$ against all fourteen $H^2(V)$ classes by inverting the residue matrix, checking both orders. Write $A_i$ for the 23 $H^1(V)$ classes. The first field is the block matrix with top-right $\sum A_i l_i$, bottom-left $\sum c_j B_j$, zero diagonals. Only character-zero flavors condense. The top-left square has class zero precisely when the eight mesons indexed by the lepton entries of the archived table vanish. Each prohibited meson has its own singlet derivative. The lower square always projects to zero. This leaves 46 of 54 possible individual mesons.

**VERIFIED.** Let $P$ solve $dP(w)=w$ on an exact source, with $d$ including Čech, monad and Koszul parts. The second diagonal correction is minus the primitive of the square plus a closed singlet $s$. Acting on a spectator $A_k$ requires also the first correction to that spectator through the lower block. The resulting transferred map is
$$
N=M(s)-\sum_{ij}I_{ij}U^{ij},\qquad
U^{ij}_{hk}=\left\langle B_h,
P(A_i B_j) A_k+A_i P(B_j A_k)\right\rangle .
$$
For the charged cubic F equations use $N l=0$ and $cN=0$ on invariant flavors. The latter contraction is checked separately by computing $B_h P(A_i B_j)+P(B_h A_i)B_j$. Every primitive is checked by reapplying the full differential. The bracketed expression is closed after the two terms are summed. [run.log](run.log) gives every nonzero entry of the 46 matrices, including lepton rows. The result is exact for this splitting. Changing the neutral second-order primitive can shift a trilinear term between $s$ and $U$. Allowing all $s$ protects the bound from this ambiguity. Charged second-order off-diagonal additions cannot contribute to the off-diagonal cubic obstruction or the projected spectator mass at this order.

**VERIFIED.** Put
$$
(a,b,c',d)=(I_{10,13}, I_{14,13}, I_{17,7}, I_{21,7}).
$$
Each colored matrix has four rows. A full rank requires $(a,b)\ne0$ and $(c',d)\ne0$ because two rows have support only in those respective pairs. But the charged equations in columns 21 and 14 require $b c_7=0$ and $d c_{13}=0$. Both columns $c_7,c_{13}$ must be nonzero for the requested support. Hence $b=d=0$. Now row 7 of $N l=0$, contracted with $c_7$, requires
$$
a c'/2-bd/3+s_{24} I_{22,7}=0.
$$
The last meson is already forbidden. Thus $ac'=0$, impossible. This holds for arbitrary complex flavor superpositions. [Spectators.lean](Spectators.lean) verifies the domain implication. Z3 checks the Boolean support contradiction.

**VERIFIED controls.** Use the two occupied R directions with one pair per direction, unit products, and all unspecified second singlets zero.

| Pairs | Unit singlets | Q, up ranks at order two | Charged cubic F |
|---|---|---|---|
| (0,8), (3,2) | none | 0,0 | pass |
| (14,7), (21,13) | none | 0,0 | pass |
| (10,13), (0,8) | 16,24 | 3,3 | pass |
| (10,13), (17,7) | 24,25 | 4,4 | fail |

**VERIFIED.** The last control preserves neutral quadratic flatness. Omitting charged F would give a false success. The sharp third line is a finite jet. With no closed additions, 728 of the 783 unit-product cubic-superpotential controls also pass the next charged equations. The count uses distinct flavors and simultaneous exchange, with no weighting as a statistical sample.

## All-order formal branches

**VERIFIED.** For each pair choose one independent trivial summand and one surface. In the rival take the x surface for (3,2) and y for (0,8). The x-cubic $x_3^3$ and the y-cubic $y_3^3$ represent the **same** class 0, as checked by direct reduction. For the historical main alignment take x for (14,7) and y for (21,13).

**VERIFIED.** In each block take as sources the Euler, coordinate and cubic summands of that surface and its one trivial summand. Allow the same targets except for Euler, adding the bilinear normal 12 as a target. Only that surface's cubic Koszul bit is allowed. Ordered products remain inside this space. The other block cannot compose in either order, since their only common target 12 is never a source. Internal arrows preserve the restriction. The only arrows that could insert a bilinear Koszul generator go from Euler to 12 and cannot compose on either side. Čech contraction and projection preserve the restrictions too.

**VERIFIED.** Shift the five weights of an arrow by the first charged input weight times (trivial target indicator minus trivial source indicator). Restrict to multiples mod three of the sum of the two charged weights of this pair. Weights are additive and both representatives are included. The transferred block dimensions and outgoing ranks in degrees zero to three are $(11,26,10,0)$ and $(10,10,0,0)$ per rival block, $(7,19,9,0)$ and $(6,9,0,0)$ per main block. Thus $H^2=0$ for all four blocks. By associativity the next source is closed whenever lower terms solve the equation. A primitive exists inside the block at each order. The two solutions add, giving formal branches for arbitrary amplitudes of the paired entries.

**VERIFIED.** For a spectator in $E$ keep all targets except Euler and exclude the bilinear Koszul bit. The original charged inputs are all in this module, which is closed under the differential and action of both blocks. There is no ambient degree-two cohomology basis element in this restriction. Thus each charged input can be lifted recursively to all orders. Neither nontrivial deck character has an incoming degree-zero cohomology class, since the only extra sections belong to the trivial summands. Consequently all seven inputs and four conjugates in each spectator sector persist on these particular branches. This conclusion survives an invertible complex gauge change. It requires the restrictions on higher corrections.

## Moment maps and low-energy interpretation

**VERIFIED algebra.** Canonical matched amplitudes solve the traceless L and R moments. For arbitrary positive constant flavor metrics write $A=l^\dagger g_L l$, $B=c g_C c^\dagger$ on the occupied right plane, absorbing any transpose convention into $g_C$. For two independent flavors on each side, $A,B$ are positive definite. A positive complex gauge transformation $l\mapsto lX^{-1}$, $c\mapsto Xc$ preserves every meson and holomorphic zero. Complete X to an $SL(3)$ transformation by the inverse determinant on the unused axis. The R equation becomes $A=ZBZ$ for $Z=X^2$. Take
$$
Z=B^{-1/2}(B^{1/2} A B^{1/2})^{1/2}B^{-1/2}.
$$
Equality of the transformed traces then kills the L moment as well. The log checks a non-diagonal metric for which the canonical amplitudes fail before this repair. **CONDITIONAL.** For regular gauge-invariant higher Kähler terms and no Fayet–Iliopoulos source the local broken-direction Jacobian after scaling out the squared amplitude is an orbit Gram matrix, invertible on the broken generators. The unbroken generators fix the fields. This permits local perturbative moment repair assuming a regular family. No actual compactification metric, convergence or stability proof is supplied.

**CONDITIONAL.** The two independent directions leave color and $SU(2)_L$ with $6Y_L=(-1,-1,2)$ and $6Y_R=(-4,2,2)$, breaking twelve generators. No colored Goldstones are eaten. Vectorlike matter has cancelling anomalies and each net family gives the anomaly-free Standard Model quantum numbers. The invariant topological indices stay at three. With only these light multiplets and unbroken supersymmetry below the breaking thresholds, four extra Q and four extra up pairs give $b_3=-3+2p_Q+p_u+p_d\ge9$. They do not decouple anywhere on the two restricted formal branches. On the finite rank-three jet at least one pair of each has no mass through order two, with a possible later onset. Canonical scales of the nonzero leading masses are singular values of the canonically normalized N times the squared common amplitude divided by the heavy scale, in dimension-one field units.

**UNRESOLVED.** The induced exterior-square masses, later corrections on the rank-three jet, additional first-order singlets, and the full joint vacuum problem remain open. The previous rank-15 down ceiling for the rival was a permissive symmetry count. This calculation attacks it through two other necessary spectator sectors. An unconstrained spectator Wilson tensor with full rank can reproduce the same symmetry and cubic inputs if the compactification transfer requirement is dropped.

**VERIFIED replay.** Run `bash replay.sh`. Python 3.12, SymPy, z3-solver and Lean 4.19 suffice. The calculation uses the parent ambient.py and couplings.csv without changing those inputs. Formal checks cover the displayed implications, not the geometric or physical assumptions.
