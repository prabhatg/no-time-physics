# When can entanglement measure a distance?

The observer gets many independent preparations of six named quantum registers, each with three levels. The order has to identify a common preparation, a boundary and six ports, specify which events can share a tensor and a cut, and permit joint measurements. In the primary model it also promises a tree with two degree-four internal vertices. It need not tell the observer which three outputs belong together. No ambient embedding or elapsed time enters the estimator. A partial order alone supplies neither this promise nor the Hilbert spaces, amplitudes, tensor product, phase standard or an area unit.

## One generating rule

Take the [three-qutrit secret sharing code](https://arxiv.org/abs/quant-ph/9901025) over the field with three elements. Prepare the central pair in $\sum_s\sqrt{p_s}|s,s\rangle$. Each end acts by the same isometry

$$V|s\rangle=3^{-1/2}\sum_r|r,r+s,r-s\rangle.$$

A qutrit is a three-level quantum system. Three records at an end form a branch. Locally this can be implemented with a uniform coherent register, a blank and an invertible linear extension of the two-input map. A source supplies the common pair before the branches separate. A vertical cut of a wire has capacity $\log 3$ nats. The primary source has $p_s=1/3$. This is an exact finite [perfect-tensor construction](https://arxiv.org/abs/1503.06237), motivated by [Ryu and Takayanagi](https://arxiv.org/abs/hep-th/0603001), [Van Raamsdonk](https://arxiv.org/abs/1005.3035) and [random tensor networks](https://arxiv.org/abs/1601.01694). It requires no random or infinite-dimension limit. It proves no AdS duality.

**Proof for every boundary region.** Each retained pair determines both s and r. Tracing out two ports thus annihilates off-diagonal logical matrix units and sends each diagonal one to the uniform single-port state. With two retained ports, permute their basis to s and the missing port's value. The full isometry in this basis is the input times a Bell pair with the missing port. These channel statements hold with any reference system. With zero or three ports one loses or retains the entire input.

For i and j ports kept on the two sides, let $m_i=1$ for i equal to 1 or 2, zero otherwise, $b_i=1_{i\ge2}$ and $h=-\sum p_s\log p_s$. Add the exposed Bell entropies and the entropy of the logical pair when exactly one input survives.

$$S(i,j)=(m_i+m_j)\log 3+|b_i-b_j|h.$$

Label each center by the majority of its terminals. This costs exactly the displayed expression with bridge capacity h. Switching a center increases its leaf cost by at least $\log3$ and can save at most h, which is at most $\log3$. Thus the expression is the **minimum cut**. Flat p gives the ordinary equal-area rule for all 64 subsets. With a tilted bridge this is a state-weighted cut. Leaving all capacities unchanged then gives a wrong answer on 32 subsets. The same wiring can even have zero interbranch entanglement. See [finite proofs](Work.lean) and the [spectral checks](network.log).

## A ruler and the price of the graph promise

All two-port states are $I/9$ for the flat preparation. Pair mutual information alone is zero. Under a uniform unknown split, even infinitely many independent pair-only trials recover the correct unordered split with probability at most 1/10. A specified pair can have hop distance 2 or 3, giving minimax absolute error at least half a hop by the triangle inequality. This argument assumes a fresh state per pair and no simultaneous higher-order records. With nonflat p the same-branch pair instead has information $\log3-h$.

For distinct ports define an operational distance on the flat family by

$$d(A,B)=3-\max_{C\ne A,B} I(A:B\mid C)/(2\log3),\qquad d(A,A)=0.$$

Here C is one other port. A full branch has entropy $\log3$, every mixed triple $3\log3$. Thus a same-branch pair admits a third port giving conditional information $2\log3$. A cross pair never does. This proves the metric equals tree hop length, including the triangle inequality. The integers 2 and 3 encode the promised geometry. There is no proper length in metres.

**Finite record budget, exploratory.** On each triple test two copies by controlled SWAP. The ±1 outcome has mean equal to purity, either 1/3 or 1/27. Take one triple from each of ten complementary pairs. Threshold at 5/27, demand exactly one branch candidate and flag ambiguous trials. An error or flag requires at least one wrong threshold. With n independent trials per triple the union bound is $20\exp[-n(4/27)^2/2]$. For n=546 it is below .05, at 10,920 six-port preparations. The independent exact binomial probability of any wrong threshold is .002476. Even assigning a full hop of error to any flagged trial bounds the expected absolute error per pair by .002476 hops. These are ideal completed preparations, no missing outcomes, drift or correlated copies. With loss, record all attempts, use independent heralding and budget a factor inverse to the usable pair fraction. Two identical classical mixtures need not have the same SWAP statistics as coherent inputs. Preparation, reset, the ancilla phase and access to joint measurements are resources.

## A simple graph with exactly the same state

A stronger rival from independent review defeats **all** passive exterior measurements on normalized outputs. Use the four-port tensor with support

$$C=\{(a,b,a+b,a-b)\},\quad D=\{(a,b,b-a,a+b)\}.$$

Each has nine equal amplitudes and any two coordinates determine a word. C is the tensor above with first ports reordered. Replace one center by the complete bipartite graph with four row vertices and three column vertices. Row i has exterior port $x_i$ and internal ports $r_i,r_i+x_i,r_i-x_i$. Enforce C, C and D respectively on the three columns by ordinary equality bonds. All seven tensors are perfect. This simple graph can be oriented with columns before rows and the external tree downstream, with no required transitive shortcuts.

The first two constraints imply $r,x\in C$. Then $r-x\in C\cap D=\{0\}$ by subtracting the last two defining equations over the field. Conversely $r=x\in C$ works, once. Thus the normalized four-port tensor is identical. Every nonuniform assignment with a rows and b columns on one side crosses $a(3-b)+(4-a)b\ge3$ internal wires. Uniform assignments cost at most two at the better label. Consequently **every terminal min-cut survives the replacement** even in the larger tree. Two external leaves of the replaced star are now four edges apart instead of two. The operational metric still returns two. Full state tomography leaves a worst-case error of at least one hop over this enlarged class.

This equivalence concerns contractions, with no promise of a deterministic local isometric implementation of the loop. Seven separately normalized tensors and twelve projections onto specified normalized Bell bras give amplitude $3^{-7}3^{-6}$ on nine exterior words, hence success $3^{-24}$ per isolated patch attempt. Counting failed preparations would distinguish that implementation. An internal test can also distinguish the three columns. In successful assignments the third is fixed to zero while each port of the first is uniform. A phase on one third-column bond therefore has no effect whereas the corresponding first-column phase changes a logical amplitude. This supplies a way to test the hidden wiring if controlled interventions are available. Classical routing and postselection costs do not follow from the static state.

## What the two Newton coefficients count

Use $\hbar=c_{\rm light}=1$, $M^2=(8\pi G)^{-1}$ and a separately measured cell area $\ell^2$. Set $\beta=M^2\ell^2$ and $\eta=S\ell^2/A$. For b independent maximally entangled bonds of dimension D per cell,

$$\eta=b\log D=2\pi\beta,\qquad G=\ell^2/(4b\log D).$$

The second equality in the first relation is the **area identification**. A qutrit edge has area $4G\log3$ once G is calibrated. At one bond per cell the model gives $G/\ell^2=.227560$. Tensor two copies on the same order and this halves. Both saturate their cuts. Relabeling hidden ports, changing D and changing the area map have no order-only test here. At fixed measured entropy per area, re-encoding a dimension-nine edge as two qutrits is merely a convention.

|Calibration|Required nats per cell|Qutrit bonds per cell, mean|Equivalent W|
|---|---:|---:|---:|
|LAW-0173 reduced spacing $\ell=1/M$|$2\pi$|5.719202|$24\pi$|
|Conventional Planck spacing $\ell=\sqrt G$|1/4|.227560|3|

A single flat bond per reduced cell would require $D=e^{2\pi}=535.49166$, between integers. A mixture of cells or Schmidt weights can match the mean by construction. Neither target is independent if the cell itself is defined from G.

[LAW-0173](../LAW-0173/induction.md) in its specified regulator gives $\beta=W/(24\pi)$, $\eta=W/12$. This is the shared renormalization discussed by [Susskind and Uglum](https://arxiv.org/abs/hep-th/9401070). Minimal massless Standard Model weight $4+45-48=1$ supplies **1.32629%** of the reduced target, leaving **98.67371%**. At maximum response $\sqrt2$ and even dropping the negative vectors one needs 53.31460 positive units, above 49 or 52 with three sterile Weyl fields. These are regulator-dependent weights. A dual boundary count could encode the same physics. Adding the bulk and boundary numbers would double count it without a separate bare term. The new model trades the species assumption for a boundary density. It has not independently predicted G.

In [GW150914](https://arxiv.org/abs/2012.04486) Isi et al. found posterior support for area nondecrease of 97% with overtones and 95% without. A fixed positive entropy coefficient preserves that sign. The comparison cannot measure the coefficient, and this network has no merger evolution guaranteeing that a final cut grows. A closed unitary inverse of the preparation can shrink it. A horizon theorem needs additional dynamics.
