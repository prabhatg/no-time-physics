# Energy, exchange and one quantum of action

## What is being assumed?

Let the open ladder have $L$ squares, $E=3L+1$ links and $2L+2$ vertices. Each carries a qubit. The instruments A, B, M, R add four neutral qubits. For every vertex fix

$$C_v=Z^m_v\prod_{e\ni v}Z_e=g_v,\qquad g_v=\pm1.$$

Each electric bit pattern determines one compatible matter pattern. This gives an isometry from the $2^{E+4}$ reduced basis onto the sector. Each logical $X_e$ acts physically as $X_e X^m_{v_1}X^m_{v_2}$, so the matter changes at both endpoints. A four-edge product around a square cancels all matter flips. The product of the Gauss signs fixes matter parity. Particle number can change by pairs. This is a discrete parity model. See [related work on eliminating gauge degrees of freedom](https://arxiv.org/abs/2206.00685) for background. The construction and claims below refer to this particular ladder.

In reduced coordinates use

$$H=\sum_e (u_e Z_e+t_e X_e)+\sum_v m_v g_v\prod_{e\ni v} Z_e+\sum_p K_p\prod_{e\in p}X_e+\sum_{\alpha=A,B,M,R}(a_\alpha X_\alpha+b_\alpha Z_\alpha+d_\alpha Z_\alpha Z_{r(\alpha)}).$$

The anchors $r$ are rungs $0,L,\lfloor L/2\rfloor,1$ respectively. Set $b_R=0$. All other displayed coefficients must be nonzero. [Numerical values and acuity targets](protocol.md) are independent inputs in units of energy $\epsilon$. An independent work accounting for H is essential to the interpretation. Defining H by observing the frequencies would make the test circular.

Assume $U(t)=\exp(-itG)$ with time-independent Hermitian G. Energy expectation fixed for every pure state implies $i[G,H]=0$ by differentiation and polarization. Exact conservation on a few trajectories is insufficient. Allow arbitrary real coefficients on the union of all reduced Pauli strings confined to one of these patches.

1. Four links around a square.
2. All links incident on a vertex.
3. One neutral and all links at its upper anchor vertex.

Identity is unrestricted. There is no restriction to the Pauli axes appearing in H. The locality assumption applies **after** reduction. A raw local operator multiplied by Gauss constraints can have several descriptions. Arbitrarily many adjoining patches, operators joining two neutrals, time-dependent generators and dissipative channels are outside the result.

## Why the remaining coefficients agree

Write $P(x,z)=i^{|x\land z|}X^xZ^z$. A noncommuting pair contributes its bitwise XOR label with sign $\pm1$ in $[H,G]/(2i)$. For a given output and candidate word the partner, if present, is unique. Write $G_P=h_P r_P$ for each word in H and use free coefficients $u_Q$ on extra words. Every row sums contributions of two types.

- An extra word contributes $\pm h_P u_Q$.
- The two orders of an energy pair combine into $\pm h_P h_Q (r_Q-r_P)$.

Drop terms already proved zero. A single remaining contribution either removes an extra coefficient or equates two ratios. Rows with multiple remaining contributions give no such inference. This avoids cancellation assumptions, including assumptions of generic disorder or a nondegenerate spectrum. Iterate only these implications.

**Finite reduction for all lengths.** Assign a horizontal link to its left column, a rung or apparatus to its own column, and a word to its minimum occupied column. All input words have column diameter at most one. At column $j$ assume that for earlier columns all extras vanish and all energy ratios agree. For $j=0$ start with no equalities. Use only rows whose output column is in $[j-1,j+3]$. The factors of a contributing pair must overlap. Their union has diameter at most two and contains the output support, even if some factors cancel. Hence all contributors lie in $[j-3,j+5]$. To decide membership, one need only locate the defining star, square or neutral anchor and its incident links within a further two columns. Out-of-range sites are absent.

The only markers in this padded band are the left and right ends and the four anchor positions. The tuple $(0,1,\lfloor L/2\rfloor,L)-j$, clipping values below −5 or above 7 to distinct sentinels, fixes the row incidence up to translation. It also fixes whether a preceding ratio exists. Coefficient values and multiplication signs cannot alter either elimination rule. Unknowns in later columns may be eliminated in the window, but no prior conclusions about those columns are used. If every extra at $j$ is removed and every ratio there belongs to the previous class (one class at the left edge), the induction advances.

[First enumeration](windows.py) verified 592 column steps for lengths 2 through 33 in [windows.csv](windows.csv). [Second enumeration](independent.py) rebuilt the geometry with coordinate sets and a different merging algorithm for all 155 distinct signatures. Every representative advanced. [Z3 coverage](coverage.smt2) found no integer $L\ge2,0\le j\le L$ outside the list. Induction yields a single traceless direction for arbitrary real nonzero coefficients on this support. The argument combines a mathematical reduction with trusted finite computations. [Lean](Gauge.lean) checks supporting lemmas. It does not check the entire enumeration.

**Sectors.** Within each fixed sector the result is $G_g=s_g H_g+b_g I$. If a change to one Gauss sign leaves the generator coefficient of some distant unchanged nonzero hopping exactly unchanged, the two slopes must coincide. Connect sectors by such steps (pair steps if total parity is fixed). This is an extra operational locality condition. Without it $(1+0.1 C_0)H$ gives slopes 1.1 and 0.9 while conserving H. Sector phases remain inaccessible to sector-preserving operations. Positivity and the numerical scale require an orientation and a calibration. Disconnected apparatus can set separate scales.

## Independent finite checks and limits

[Modular elimination](locality.py) multiplies H by 100 and uses two primes, 65537 and 1000003. A nonzero minor modulo either prime is nonzero over the rationals and reals. H supplies the complementary upper bound. The two sign choices at each of $L=2,3,4,5,8$ agree. At five squares the matrix has 7,463 rows, 2,031 columns and [2,030 pivots](minor.csv) in the positive sector. Dropping the B coupling leaves two independent energies and rank 2,029. The second implementation also rejects this last-column certificate. Adding every operator on two adjacent squares gives ranks 16,862, 32,990 and 49,118 at lengths 2, 3 and 4, each one below full column rank. Only the original patch family has the all-length proof. [Rank data](rank.csv) · [Enlargement](expand.log)

If arbitrary products of two patches are admitted, $H^2$ is possible. Its nonzero $Z_A Z_B$ term requires a span of L. At L=5, 1,391 of 1,645 traceless terms lie outside the original class, carrying 92.76% of the traceless Hilbert–Schmidt norm (ratio of norms). Consider $G'=H+0.01(H-cI)^2$ in the chosen units. Project all but A onto zero, with c the scalar environment expectation. In this block $H-cI$ has only A's X and Z. Its square after projection is scalar because the off-block flips are independent of A and the two A axes anticommute. Thus the initial calibration agrees. Across a disconnected spectator energy shift q the extra cross term is $0.02 q(H-cI)$. In [direct evolution](audit.log) the initial $Z_A$ slope for plus-Y goes from 0.86 to 0.8772 for q=1. The linear generator stays at 0.86. Requiring $f(x+y)-f(y)=f(x)-f(0)$ on all accessible natural increments forces affinity there. Extension to the reals needs regularity and adequate accessible increments.

**Finite precision.** Use $\|A\|_2^2=\mathrm{Tr}(A^\dagger A)/d$. The minimum nonzero singular value of $[H,\cdot]/(2i)$ on unit perturbations orthogonal to H falls from 0.06353 to 0.04605 for full patches at L=2 to 5. On the energy words alone it falls from 0.06048 to 0.005845 for L=4 to 64. Separately set $G_P=h_P(1+0.1j_P/L)$. All terms touching A are unchanged. The free B gap grows by 10%. The ratio $\|[H,G]/(2i)\|_2/\|H\|_2$ falls by a factor of 26.4 between L=4 and 128. Only overlapping pairs contribute, with weight differences at most $0.1/L$. For these bounded couplings the number of pairs is linear in length, row multiplicity bounded and squared H norm extensive. This gives an $O(1/L)$ upper bound. It concerns normalized mean-square errors. It does not bound worst-case energy changes over arbitrary observation times. [Singular values](gaps.csv) · [Gradient test](gradient.log)

## What the apparatus records

The two input states are complex conjugates. Every projector of real symmetric H is real, so all initial energy probabilities coincide. [Chebyshev evolution](evolve.cpp) uses a diagonal plus flip norm bound, orders 330 and 359 in the five-square refinement, and 29 samples per sign. For positive Gauss signs the peak absolute differences are 0.09830 for A, 0.006149 for B, 0.005024 on the far rung, 0.003615 on the final magnetic loop and 0.005792 in recoil energy. All four thresholded responses passed in each of the three main runs. For plus phase at times 5 and 10 in $\hbar/\epsilon$, return probabilities 0.9750 and 0.9528 select conditional A readings 0.6360 and 0.4373. The bit cannot label a unique event. The negative phase and both other runs also pass the return test.

Across these runs the energy drift stays below $4\times10^{-13}$, parity leakage is zero and refinement changes sampled readings by at most $9.06\times10^{-14}$. At L=1 an independently assembled raw 4,096-dimensional description projects to 256 dimensions, with trajectory errors below $1.8\times10^{-14}$. These are numerical consistency checks, with common apparatus and energy inputs. [Audit](audit.py) · [Records](wave5_0.csv)

A nested commutator starting on the first upper edge requires at least L local steps to reach the far rung and another to reach B. This support argument gives no sharp arrival time in continuous evolution. Changing magnetic weights by factors 0.5 and 2 at L=3 gives a late far-rung difference of 0.22336 despite the same phase calibration. Neither a vacuum speed nor a complete circuit follows from this response.
