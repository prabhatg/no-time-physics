# The terms the quartet alone misses

**Result.** At one twisted site and large g the repaired cell has a unique ground ray and a very small neutral gap. The coefficient of $t^4/g^3$ in that gap is $1.5924798142\times10^{-8}$. In the same invariant nine-state space a quartet-only computation gives 9.8931. The difference matters even to qualitative conclusions about a useful gap. The following is an analytical reduction with [exact algebra and rational bisection](fourth.py), following the [additional forecast](fourth-plan.md). This is the full fourth order for a single twisted cell. The translational lattice also has hopping paths across sites.

## Eliminate the cap

Use [the one-cell conventions](bell.md) with the full repair $G=(|0\rangle+|F\rangle+|q\rangle+|\bar q\rangle)/2$. Here $q=Q^\dagger|0\rangle$ is the normalized real quartet from [LAW-0298](../LAW-0298/symmetry.md). The A copy uses the same coefficients. In units g, write $D+\lambda T$, $D=1-P+P_-$ on B, $P=|G\rangle\langle G|$, $P_-=|G_-\rangle\langle G_-|$, $\lambda=t/g$, $T=\sum_i(a_i^\dagger b_i+b_i^\dagger a_i)$. Let $R=1-P-P_-/2$ be the reduced inverse. A graph of low states $p+Xp$ obeys

$$X=-\lambda RT(P+X)+\lambda RXPTX,\qquad H_{\rm low}=\lambda PTX.$$

Expand about zero. B parity removes odd orders of the effective operator. After a single hop the cap costs one. The second-order term is $-PT^2P=-16P$. The folded path through this scalar shift contributes $+256$ at fourth order. For the other path the middle inverse removes P and halves the $P_-$ channel. Identifying the range of P with the A space gives

$$H_{\rm low}=-16\lambda^2 I+\lambda^4 W+O(\lambda^6),\quad
 W=512I-\langle T^4\rangle_G+\tfrac12 X_-^\dagger X_-,\qquad
 X_-=\langle G_-|T^2|G\rangle=(r-16)/\sqrt2,$$

where r counts A particles. Replacing the middle inverse by the identity would lose a number-dependent term.

## Determine every matrix element

Let $R_q$ be the two-particle density of q on antisymmetric pairs, with trace 6. Write $\mathcal D(R_q)$ for its ordinary two-body lift to A, formed with ordered pair creation and adjoint pair annihilation. In occupation r the identity pair matrix lifts to $\binom r2$. The cap pair density is $R_G=7I/16+R_q/2$. Indeed q has one-body density $I/8$, and its real hole complement has pair matrix $3I/4+R_q$ by reordering the fields. Different number sectors do not interfere in number-conserving contractions.

On a fixed A and B occupation string let m count singly occupied pairs. Four hops returning to that string give $m+6\binom m2=3m^2-2m$. For a fixed A subset of size r, $m=r+N_B-2N_{B,\mathrm{subset}}$. In G one has $\mathbb E m=16$, $\mathrm{Var}(N_B)=200$ and $\mathrm{Cov}(N_B,n_{B,i})=200/32$ by symmetry. Hence
$$\mathrm{Var}(m)=200-24r+8\sum_{i<j\text{ in subset}}[(R_G)_{ij,ij}-1/4].$$
This holds in every rotated basis, since the one-body densities in the number sectors are scalar. Equivalently, four distinct exchanges give 24 copies of a pair transfer, and a twice-used spectator contributes the sum over its occupation. The diagonal formula on every Slater determinant fixes the number-preserving block by polarization in the individual orbital vectors and their conjugates. The other allowed changes are ±4. Each ordered four-transfer contraction is $q_{ijkl}/2$ by the two coherent paths, with positive reordering sign. Thus the full operator is

$$\boxed{W=-760+64r+\frac{r^2}{4}-\frac92\binom r2-12\mathcal D(R_q)-12(Q^\dagger+Q).}$$

The last term agrees with [the previous vertex](../LAW-0298/uniform.md). On a larger slab, replacing each A creation or annihilation in the normally ordered four-field terms by the corresponding sum of Wilson hops gives the connected four-survivor contribution from a single cap. Distinct caps cannot contribute a connected contraction with four external legs at this order. For disjoint cap averages the disconnected products cancel in the folded terms, and contracting a survivor reduces the external degree. Scalar and quadratic corrections on the full slab require separate treatment.

## Nine states inside the 2³²-dimensional A space

Build the ten normalized pairs $P_i^\dagger$ from the symmetric Clifford intertwiners times the spin antisymmetric tensor, dividing the signed pair vectors by 4 and restoring i on the odd-indexed generators. The [inherited construction](quartet.py) is included unchanged. Put $S^\dagger=\sum_i(P_i^\dagger)^2=\sqrt{30}Q^\dagger$. The pair-density identity checked on all 496 pair coordinates is
$$R_q=\tfrac3{10}\Pi_{10}+\tfrac1{120}\Pi_{\rm triplet}.$$
The first projection is onto the ten pairs. The second is ordinary spin triplet with antisymmetric internal labels. The script checks all 1000 commutators after stripping phases,
$$[[P_i,P_j^\dagger],P_l^\dagger]=-\tfrac18(\delta_{ij}P_l^\dagger+\delta_{il}P_j^\dagger-\delta_{jl}P_i^\dagger).$$

Commuting through $S^\dagger$ gives $[[P_i,P_j^\dagger],S^\dagger]=-\delta_{ij} S^\dagger/4$. Accordingly on the unnormalized $|k\rangle=(S^\dagger)^k|0\rangle$, $[P_i,P_j^\dagger]$ acts by $\delta_{ij}(1-k/4)$. A further commutation gives $[P_i,S^\dagger]|k\rangle=(3-k/2)P_i^\dagger|k\rangle$. Summing the recurrence yields

$$P_i|k\rangle=c_k P_i^\dagger|k-1\rangle,\qquad c_k=k(13-k)/4,\qquad
 S|k\rangle=c_k(9-k)(4+k)|k-1\rangle/4.$$

Therefore $k=0,\ldots,8$ are nonzero, with the last the full state. All are spin singlets. At $r=4k$ the lifted pair-density eigenvalue is $3c_k/10+3r(r-2)/960$, using the sum of triplet projections from total spin zero. The squared off-diagonal entry of W from k to $k-1$ is $144c_k(9-k)(4+k)/120$. The tridiagonal matrix is irreducible. Rational determinant recurrences with sign counts isolate its lowest two eigenvalues [in the log](fourth.log).

## Exclude every other state

On the orthogonal complement there are no r=0 or 32 vectors. For r through 16, the lifted pair density is bounded above by the smaller of $0.3\binom r2$ and $1.5r+\binom r2/120$. For the second bound each normalized pair has canonical skew decomposition $\sum_l u_l a_{2l}a_{2l-1}$ in a suitable basis with $\sum|u_l|^2=1$. Cauchy–Schwarz bounds its squared norm on a unit r-state by the expected number of occupied such pairs, at most $r/2$. Sum over the ten directions. Use particle-hole symmetry above half filling.

Normal-ordering $[Q,Q^\dagger]$ cancels the eight-field term. The remaining terms are identity, $-r/8$, the pair-density lift and the negative of a positive three-density lift, according to four, three, two and one contracted indices respectively. Thus $B_r=\|Q^\dagger|_{\mathcal H_r}\|^2$ obeys
$$ B_r\le B_{r-4}+1-r/8+0.3\binom r2,\qquad B_r=B_{28-r},$$
with missing edges zero. Subtract $12(\sqrt{B_r}+\sqrt{B_{r-4}})$ from each diagonal lower bound, using $2xy\le x^2+y^2$. The [integer square-root checks](fourth.py) give a complement above −708. Both lowest eigenvalues lie below −760. They are neutral. The lowest charged cost in W is between 53.67 and 64.90, using the sharpened complement bound and an r=1 trial.

## A finite-g check

For complex $|\lambda|\le1/256$, $\|T\|=32$ and the graph map above sends $\|X\|\le1$ strictly inside itself with Lipschitz constant at most $3/8$. Its analytic fixed point gives $\|H_{\rm low}\|\le1/4$. At real λ the invariant graph is the low cluster by continuity and the free gap. B parity makes $H_{\rm low}$ even. Cauchy's coefficient bound gives an error after subtracting second order and dividing by $\lambda^4$ at most
$$256^6|\lambda|^2/[4(1-256|\lambda|)].$$
At $g/t=10^{12}$ this is less than $7.04\times10^{-11}$ per scaled eigenvalue. Although the graph coordinates need not be orthogonal, the unperturbed W is Hermitian. Its resolvent confines the perturbed spectrum to error disks, and continuity along the straight perturbation preserves the count in each disjoint cluster. The tiny neutral gap therefore remains strictly positive at this explicit finite benchmark. This conservative certificate does not fill the intermediate interval between [the Bell bound](bell.md) and this limit.
