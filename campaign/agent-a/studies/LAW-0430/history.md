# Which dimension does the growing population have?

A direction in a memory becomes a place only if actual events populate the proposed space and can exchange signals along its causal order. The [opening test](gate.md) distinguished possible extensions from actual histories. Following [#912](https://github.com/prabhatg/no-time-physics/pull/912), this file adds a scale test. The growth family, radii and split rates below are exploratory. They were not part of the [initial commit](https://github.com/prabhatg/no-time-physics/commit/c0e8efb3bebf52bc7a6b8b5345b8a54eafd95340).

## Local birth law

Start with one blank root. Every new event independently creates one successor with probability $1-p$ or two with probability $p$. Each successor inherits its parent's history by reference and adds one fresh immutable entry, with unit weight and an independent uniform mark on the pure response sphere. Distinct children are distinct events even when their records agree. All edges persist. Only the parent supplies a record. There is no deletion, merging, neighbor search or external ordering of independent births. Depth is the number of preceding edges. The finite experiment explores this random tree to a specified depth. At fixed size it needs blank memory for every new entry. The formal infinite process assumes an unlimited supply. There is no energy or information conservation law for that supply.

The split probability is the only scalar growth parameter. The marks live in arbitrary dimension d, with an optional independent probe law selecting d = 3 in [cone.md](cone.md). Branching applies to classical records. A qubit control is a separate run along a selected path. In particular no unknown quantum state is copied. One-parent inheritance is a restrictive assumption. It evades the problem of selecting an old pairing by abandoning pairing. Past ancestry becomes locally available to the child. The cost is a complete lack of lateral communication.

## Three dimension tests, three different answers

1. The set of possible register values at fixed positive dose is a d-ball. This is the image of *all preparations*, even if a particular history visits only one point at that dose.
2. The causal interval from the root to an event at depth R is a chain of R+1 entries, at every p. Volume grows with exponent 1, incompatible with the fourth power expected inside a homogeneous 3+1 dimensional causal diamond at fixed density and with depth proportional to proper time.
3. Give actual edges unit length for a graph diagnostic. Write $N_R$ for the shell population and $B_R=\sum_{j=0}^R N_j$ for the rooted ball in the undirected graph. Define $D_R=\log_2(B_{2R}/B_R)$. This is a finite volume growth exponent. It is neither the dimension of a smooth manifold nor its spectral dimension. For p = 0, it tends to 1. For **every fixed p > 0**, $D_R$ tends to infinity almost surely. On a layer there are no inherited spatial edges. Even allowing travel back up the tree, distance at equal depth is twice the depth lost to the last common ancestor. This ultrametric obeys the strong triangle inequality. Limits preserving those distances cannot contain an ordinary line segment.

### Why the apparent three disappears

At each birth the offspring generating function is $g(s)=(1-p)s+ps^2$. Write $g^{\circ R}$ for composition R times. Given $N_R$, the ratio $N_{2R}/N_R$ is the mean of $N_R$ copies of a depth-R population starting with one event. Since $N_R\le B_R\le(R+1)N_R$, the event $D_R\le d_0$ implies that this mean is at most $K=(R+1)2^{d_0}$. Apply Markov to the decreasing function $s^{\rm mean}$ with $s=K/(K+1)$, then convexity to bound its expectation by that for one copy. Thus

$$
\Pr(D_R\le d_0)\le s^{-K}g^{\circ R}(s)<3g^{\circ R}(s).
$$

Until the iterate x falls below 1/2, the gap $1-x$ grows by at least $1+p/2$ per generation. After that x contracts by at least a factor in the sense $g(x)\le (1-p/2)x$. For fixed $d_0$, the initial gap is of order $1/R$. The first stage takes at most $O(\log R)$ steps and the remaining bound is summable. Borel–Cantelli for each positive integer threshold gives the claim. No independence across R is needed. The bound also holds for independent varying rates bounded below by p by coupling each descendant subtree to the slower law.

|Split probability|Mean D at R = 48 ± Monte Carlo SE|Fraction at or below 4|Upper bound on probability at or below 4 at R = 512|
|---|---:|---:|---:|
|.05|3.24410 ± .00469|.9246|1.539 × 10⁻⁷|
|.10|6.50079 ± .00300|.0043|2.391 × 10⁻¹⁹|
|.25|15.45194 ± .00011|0|3.723 × 10⁻⁵⁹|
|.50|28.07820 ± .000002|0|1.335 × 10⁻¹⁴⁷|

Each simulation uses 20,000 independent trees with exact binomial population updates. The last column is analytic and applies even when simulation would exhaust memory. The .05 bound is uniform over [.05,1] by monotonicity of g in p and x in the required directions. At R = 512 the bound also gives $D_R>19$ with at least 99% probability throughout that range. For calibration the exact lattice balls $\sum_k 2^k {d\choose k}{R\choose k}$ give 1.99859, 2.99788 and 3.99717 in dimensions 2, 3 and 4. These grid controls use externally supplied geometry.

[Growth code](growth.py) · [All scales](growth.log) · [Z3](solver430.py). The solver checks the envelope and contraction inequalities and a 512-step upper sequence with denominator $10^{24}$ for the .05, $d_0=4$ bound. Probability arguments are analytical. The separate decimal calculation uses upward rounding. A printed 0 as lower dimension bound only uses strict ball growth.

## A signal test fails even with perfect counters

Select two independent paths after a forced fork, at lengths n and 2n past their common event. They are incomparable. Their displacement difference Y is a sum of 3n independent isotropic unit vectors after reversing the shorter path. Thus $E\|Y\|^2=3n$. The [counter order](cone.md) reports forward inclusion whenever $\|Y\|\le n$, with probability at least $1-3/n$. The effect survives any d. In [20,000 draws per depth](order.log) it happened 19,153 times at n = 8 and in all draws at n = 32, 64, 128 and 256. Finite subsampling can only add false inclusions. A fresh bit inserted on one branch has no path to the other, even when the counters permit one. Moreover $E\|X_n/n\|^2=1/n$ for a random path. The unit slope of one step supplies no ballistic matter speed. The longest possible path and a typical trajectory are different observables.

## Can the records themselves force branches to merge?

Here a record is a filled threshold slot in the same register family. For the two profiles $(1,\pm e_1)$ the exact union is $1+|n_1|$. Its mean on the two-sphere is 3/2, and it is outside the affine family. A dominating profile $(T,X)$ needs $T\ge1+\max\{\|X-e_1\|,\|X+e_1\|\}$. The unique smallest mean is 2 at $X=0$, so at least half a dose of new slots is required. Another upper profile $(5/2,e_2)$ fails to dominate $(2,0)$. Thus there is no least upper profile. [Lean](Work.lean) checks the quadratic reduction using y for the norm transverse to the first axis.

A selected common future is possible. Demanding the exact set union, with no extra slots, fails. Causal orders in general need not have joins. A dynamics that actually creates shared descendants still needs a rule for which incomparable parents can meet and how information gets there. A global comparison of the two registers would assume the communication in question.

## A storage test for any proposed repair

Suppose every ancestor contributes at least b fresh bits of conditional Shannon entropy in a topological order, conditioned on the public graph and all common side information. A single downstream memory from which all those bits can be recovered without error must carry at least b times the number of ancestors in bits, by the chain rule and data processing. With at most C bits added per depth the recoverable past is at most $CR/b$. A diamond with at least $cR^4$ such events requires $C\ge bcR^3$. This is a conditional constraint on a **single complete readable archive**. Distributed records, vanishing innovation, restricted queries and lossy summaries evade it. Real counters of arbitrary precision have no finite bit budget. This clarifies why a conserved running total cannot automatically stand in for a growing physical past.
