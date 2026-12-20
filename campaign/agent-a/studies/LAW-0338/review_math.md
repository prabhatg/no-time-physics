# Independent mathematical challenge to the three-arm test

I used the [registered rule](plan.md), independently summed the eight-site determinants and constructed an extra equilibrium sector. [Code](review_math.py) and [exact results](review_math.log) use only the Python standard library. The rival below is a post-design challenge.

## Sign and crossover

At zero mass let $a=1/(2L+3)$ and $b=1/(2L+1)$. Two arms with transporter phases differing by an angle $\theta$ contribute a cross term $2(1-\cos\theta)g_i g_j$ to the endpoint determinant. For equal pair factors $d$ this gives $F=s\sum g_i+d\sum_{i<j}g_i g_j$. Determinants of clamped interiors factor by arm and disappear in the third log difference. Let $F_k$ denote the endpoint determinant with k arms at b and the rest at a. For a complex Gaussian $R=F_0F_2^3/(F_3F_1^3)$. Multiplication gives

$$
 F_0 F_2^3-F_3 F_1^3 =
 3(a-b)^3(s^2-d^2ab)[d(a+b)+s][dab+s(a+b)].
$$

Thus flat transport gives $R<1$ for $s>0$. For the equilateral phases the reversal occurs precisely at $s=3/\sqrt{(2L+3)(2L+1)}$, with $R>1$ below it. At $L=0,s=1$, flat and twisted give $343/375$ and $1331/1296$. A fixed nonzero grounding eventually restores the negative sign even with twist.

## A local, finite-state rival for every arm length

**Locality by itself does not force the population effect.** A second hidden sector with positive or zero weights can cancel it. This construction uses the undirected covers with their causal signs, the marked bottom O, flat transport within each arm, and the three-element phase group for the registered twists. It requires neither a spanning-tree counter supplied as input nor a single coupling between three separated switches.

Let K be the full complex stiffness matrix, with $r_i=m^2+s\,1_{i=O}$. Stack the covariant incidence rows and the rows $\sqrt{r_i} e_i^T$ in B, so $K=B^\dagger B$. The Cauchy–Binet expansion sums squared maximal minors. Each connected component of the selected cover edges must have as many rows as vertices, or its minor vanishes. It is either a tree with one root row, contributing $r_i$, or a connected graph with exactly one cycle and no root, contributing $|1-e^{i\theta}|^2$. Eliminate leaves and gauge the remaining path to unit transport to obtain the two factors. This is the line-bundle forest expansion, compare [Kenyon, Theorems 5 and 7](https://arxiv.org/pdf/1001.4028). Every cycle inside a switched block has trivial transport. A simple cycle of nonzero weight must traverse two arms between the common endpoints, so it passes O. There can be at most one such component.

Implement the expansion with the following finite labels and factors.

1. Each site is a root or points to a cover neighbor as its parent. Roots have turn count zero. A child copies its parent's count plus one if its arrow and the parent's arrow have opposite causal signs. There is no increment for a parent that is a root. The comparison uses the parent site's outgoing sign, which can be encoded in its arrow. Use counts 0 through 8 without wraparound.
2. No directed parent cycle can obey the rule. A cycle would have zero increments, hence constant causal sign, impossible on a partial order. Conversely a simple path in a tree can reverse causal direction only at O, the top, or one of at most six block ports. All other sites have one past and one future cover, including the two internal block sites in either setting. Thus eight suffices independently of L. Valid tree orientations give unique counts.
3. Give every ordinary root i weight $r_i$. Each root starts a phase label at 1 and a Boolean label indicating whether it is O. Every child copies the Boolean and transports the phase on the parent-to-child edge. Valid trees have unique labels, including those rooted away from O. No massless zero-weight root away from O contributes.
4. Alternatively O may be a special root, with no factor $r_O$. It marks one extra incident edge to a neighbor in its own tree, checked by the Boolean. Disallow that neighbor pointing directly to O. Give this edge factor $1-\cos\theta$ where $\theta$ is the mismatch between the transported neighbor label and transport along the extra edge from O. This is determined at the edge. The tree plus this edge gives a single cycle. Conversely deleting either of the two cycle edges incident at O gives a unique assignment with a marked extra edge. The two weights sum to $2-2\cos\theta$. A cycle with trivial phase carries zero.

All label tests use local data. The sum over labels is **exactly** $\det K$. A site needs a choice of parent or root, a turn count, one bit and a phase in $\mathbb Z_3$. At O allow also a special root with one of at most six extra edges. With local port names fixed, $13\cdot9\cdot2\cdot3=702$ is a loose per-site alphabet bound. A port name identifies a neighbor and supplies no multiplicity. The count remains bounded as the arms lengthen. For continuous prescribed U(1) transport the same argument uses continuous phase constraints, and the finite-alphabet statement is restricted to the frozen finite phase group.

At fixed order and transporter, the visible Gaussian contributes a factor proportional to $1/\det K$. Coupling an independent copy of the hidden labels only to geometry and transport leaves every normalized visible-field distribution at that fixed geometry unchanged, including measurements on clamped arms when the hidden system is independent of the clamp. It cancels the determinant in the order weights before averaging. One such sector per complex copy suffices. If the remaining log weights have at most pair interactions, the resulting $R$ is 1. The compensation can also modify the distribution of annealed transport. The cancellation is conditional on the extra sector being present during the population measurement. It is testable by the population measurement itself.

**Scope and cost.** These are constrained equilibrium labels with hard zeros. They have no established preparation, single-site mixing guarantee, retarded dynamics or energy source. They allow propagation in both directions on the cover, and their marginal need not be local. They need an extra dependence on the mass and applied phase. Access to the hidden labels, to absolute work, or to a specified microscopic update can distinguish the rival. This counterexample does not refute an explicit restriction to pair log weights *after* marginalizing every unobserved variable. It refutes inferring that restriction from locality of underlying degrees of freedom. It also gives a concrete cost to any assumption that the visible Gaussian exhausts the partition function.

## Independent checks

At $L=0$ the script enumerates all parent choices, reconstructs their forced auxiliary labels and sums the allowed ordinary and extra-root weights. It compares with a separate signed determinant expansion using integer pairs for $1,\omega$ and scaled stiffness $16K$. All eight settings, $m^2=0,1/16,1$, $s=1/16,1,16$ and both phase choices agree exactly in all 144 cases. The 42 sign checks use rational expressions. The all-length result is an analytical argument. These checks do not test non-Abelian, quantized or isolated kinetic alternatives.
