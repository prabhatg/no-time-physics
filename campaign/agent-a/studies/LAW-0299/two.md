# Two sites with a target and an interacting mirror

[Forecast](forecast.md) · [Rational certificate](two.py) · [Results](two.log)

**Analytical result with exact arithmetic.** A common two-site Hamiltonian has a completely free A mode at zero momentum and a gapped interacting sector. After factoring out that A mode, at $u=g/t=1$ the ground ray is a singlet and the first line is a charged multiplet with
$$
0.00003758 < \Delta/t < 0.00005383,\qquad
W_{B(0),+}>0.4999 .
$$
This opens a tiny finite-volume gap from zero at $u=0$. The trial improvement, joint compression and line-weight test are follow-ups to the initial gap challenge. This calculation uses the **original** determinant with its enlarged symmetry.

## Model and first splitting

Use one internal layer, spatial periods $(2,1,1)$ and periodic boundary conditions. The two momenta are zero and $(\pi,0,0)$, both with vanishing spin term. The second has Wilson hopping $t=2$. Write $d=B(0)$, $c=(A(\pi)-B(\pi))/\sqrt2$ and $e=(A(\pi)+B(\pi))/\sqrt2$. Choose the two site labels $s=\pm1$. For each of M = 32 components,
$$
b_{s,i}=d_i/\sqrt2+s(e_i-c_i)/2 .
$$
In hopping units after shifting constants and factoring out $A(0)$, the full remaining $2^{96}$-dimensional problem is
$$
H=K-uV,\qquad K=\sum_i K_i=\sum_i(1-c_i^\dagger c_i+e_i^\dagger e_i),\qquad
V=\sum_s(C_s+C_s^\dagger),\qquad C_s=\prod_{i=1}^{32} b_{s,i}.
$$
It preserves global SU(32) since the spin term vanishes and the hopping is identical for all components on this box. It also preserves total number modulo 32 and has particle-hole symmetry exchanging $c\leftrightarrow e^\dagger$, $e\leftrightarrow c^\dagger$ and $d\leftrightarrow d^\dagger$ up to harmless phases. Explicitly take $c\mapsto-e^\dagger$, $e\mapsto-c^\dagger$, $d\mapsto d^\dagger$, so $b_s\mapsto b_s^\dagger$ and reversing all 32 factors has positive sign.

The free ground projection P has all c occupied and e empty. The free d occupancy set R is arbitrary, $r=|R|$. Set $Q=1-P$. In P the determinant links only the empty and full d configurations. The two sites add, giving $a=2^{1-32/2}=2^{-15}$. Write $p_-$ and $p_+$ for their normalized combinations with $PHP$ energies $-ua$ and $+ua$. All other P energies are zero. The two rays have opposite particle-hole eigenvalues, since that operation exchanges their basis states and commutes with PHP.

## Controlling excursions out of P

Put $T=QK^{-1}Q$ using the inverse on Q. For one site s let E and F project onto empty and full $b_s$ respectively. As quadratic forms $-(E+F)\le C_s+C_s^\dagger\le E+F$, by the partial isometry between these two spaces.

Let $p_i$ select the local free condition c full, e empty with d arbitrary. Its compression of $b_{s,i}^\dagger b_{s,i}$ is $1/4+d_i^\dagger d_i/2$, so the compression of either empty or full has norm $3/4$. The reversed compression of $p_i$ by either one-species projector has the same norm. The number of defective components $J=\sum_i(1-p_i)$ obeys $K\ge J$ in the common occupation basis, giving $T\le1/\max(1,J)$. Compress this function of J by E or F. All projections specifying empty or full at a site factor by component, and every product of different $p_i$ compresses to the product of their individual compressions. Diagonalizing the commuting compressed operators thus gives an average over independent binary defects with probabilities at least $1/4$. By monotonicity,
$$
\|ETE\|,\|FTF\|\le b=\sum_{j=0}^{32}\frac{\binom{32}j3^{32-j}}{4^{32}\max(1,j)}=0.1407813271\ldots .
$$
This implies $|\langle q,Vq\rangle|\le D\langle q,Kq\rangle$ on Q with $D=4b$, summing both sites and both projections. Indeed $\|E K^{-1/2}Q\|^2=\|ETE\|$, and likewise for F.

**Sharper joint bound.** Use $T=\int_0^1(y^K-P)\,dy/y$. The off-diagonal block $E y^K F$ is a product of 32 component blocks $E_i y^{K_i} F_i$. Each has norm at most $(1-y^2)/2$ by subtracting the midpoint of the spectrum interval $[y^2,1]$ inside the block. Each derivative has norm at most 2. The product derivative has norm at most $32\cdot2\cdot2^{-31}=2^{-25}$. Subtract its value at zero, divide by y and integrate to get $\|ETF\|\le2^{-25}$. The block norm on $E+F$ is at most $b+2^{-25}$, so we can take $D=2(b+2^{-25})$ after summing the sites.

## Exact leakage and energy bounds

The operator $P V T V P$ is diagonal in R. In creation, each initially occupied d label requires an e excitation. All other labels choose either d or e. If the e set has size j, the squared coefficient from one site is $2^{32-j}/4^{32}$. The two site signs project onto even j and multiply the square by four. Exclude $j=0$ and use $K=j$. The final d and e sets recover R by their intersection. Annihilation gives the complementary count with c holes, disjoint from creation whenever $j>0$. Hence
$$
L_r=f(r)+f(32-r),\qquad
f(r)=4\sum_{\substack{1\le j\le32,\ j\ge r\\ j\ \mathrm{even}}}
\binom{32-r}{j-r}\frac{2^{32-j}}{j4^{32}}.
$$
The [script](two.py) checks strict decrease up to $r=16$ and equality under complementation. In particular $L_0=2.02594\times10^{-5}$, $L_1=6.27825\times10^{-6}$ and $L_2=1.95774\times10^{-6}$ to six significant digits. Both $p_\pm$ have leakage $L_0$.

Write $m=1-uD>0$ and $h=1+uD$. For a state $p+q$ in P plus Q, complete the square in $K^{1/2}q$ to bound the energy from below by $\langle p,(PHP-u^2PVTVP/m)p\rangle$. Thus the ground energy is at least $-ua-u^2L_0/m$. On the orthogonal complement of $p_-$ the lower bound for normalized states is
$$
B=\min\{-u^2 L_1/m,\ ua-u^2 L_0/m\}.
$$
The bare trial $p_-$ and $D=4b$ give gap at least $B+ua>1.43\times10^{-5}$ at $u=1$.

A better trial is $p+(u/h)T V p$ for either $p=p_-$ or a unit vector of fixed nontrivial d charge r in P. Write its P energy as $-u\alpha$, with $\alpha=a$ or zero. The unnormalized trial energy is at most $-u\alpha-u^2 L_r/h$ since $QHQ\le h K$ on Q. Its squared norm is at most $1+u^2 L_r/h^2$ since $T^2\le T$. Therefore an upper bound in that sector is
$$
U_r=-\frac{u\alpha+u^2 L_r/h}{1+u^2 L_r/h^2}.
$$
The gap is at least $B-U_0$. The certified lower bounds in hopping units are $8.28\times10^{-6}$ at $u=1/4$ with the crude D, $3.758\times10^{-5}$ at $u=1$ and $4.838\times10^{-5}$ at $u=1.4$ with the sharper D. The nonzero ground overlap with the trial P singlet follows by the bound on its orthogonal complement. The exact ground is a unique SU(32) singlet with the same particle-hole eigenvalue.

## Identifying the first line at u = 1

Removing also all $r=1,31$ P vectors replaces $L_1$ by $L_2$ in B. The resulting lower bound exceeds $-2.726\times10^{-6}$, while $U_1<-4.898\times10^{-6}$. There are 64 orthogonal directions of the improved trial space with charges 1 and 31. Every normalized combination in each charge has the same upper bound. The ground is neutral. Min–max therefore isolates exactly 65 low states, and their projection onto the retained P rays is a symmetry intertwining isomorphism. The two charged irreducible representations, the fundamental and its conjugate, are tied by particle-hole symmetry. This proves the first line multiplicity and gives the upper gap bound $U_1+ua+u^2L_0/m$.

For an exact low state with negative energy in either the ground or charge-one space, the Q equation and $QHQ\ge mK$ give $\|q\|\le\|K^{1/2}q\|\le u\sqrt{L_r}/m$. The ground projects onto $p_-$ by its particle-hole eigenvalue. In the charge-one line choose the state whose P projection points along $d_i^\dagger p_-$, of unnormalized length $1/\sqrt2$. Since $d_i^\dagger$ preserves P and Q, the transition amplitude has magnitude at least
$$
(1-\epsilon_0^2-\epsilon_1^2)/\sqrt2-\epsilon_0\epsilon_1,\qquad \epsilon_0=0.0063,\quad \epsilon_1=0.0035 .
$$
Its square exceeds 0.4999. Total addition weight is 1/2 by SU(32) and particle-hole symmetry.

The zero A factor remains exactly free and restores its degeneracy in the full box. There is no continuous momentum here. This finite splitting, obtained using a common Hamiltonian for target and mirror, cannot be extrapolated to a bulk gap or a chiral gauge theory. The accidental number symmetry of the original cap still applies. A charged probe uses an external reference or reservoir, and the hopping, clock and box lengths are supplied.
