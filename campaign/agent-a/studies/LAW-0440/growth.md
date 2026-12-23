# Why does the return test stop at three directions?

[Supplemental protocol](growth-gate.md) · [Two-hop construction](local.py) · [Independent enumeration](growth.py) · [Outputs](growth.log)

**Hypothesis.** A packet that returns to its source often enough opens a new pair of channels. The relevant observable is the accumulated returned fraction including repeated passages. It can exceed one even though the total packet weight at any depth is exactly one. No energy is created at crossings. This statistic is the diagonal of the same Green function that sets the static force.

## Rules and resources

Begin with one pair of inverse ports. Each new pair commutes freely with the others, has infinite order and introduces no other relations. On first request construct a missing neighbor and the reverse port. Starting at the seed, send fractions $1/(2d)$ to the neighbors, independently of the incoming direction. For a fresh launch at rank $d$, add the next port pair at

$$
T_d=\inf\{t\ge1:\ S_d(t)=\sum_{k=1}^t(P_d^k)_{00}\ge 1\}.
$$

Each epoch writes an immutable trace. Reset the packet and counter on promotion. The previous patch embeds in the next via the old ports. A tagged new wave can introduce the next pair as it reaches each site. The two programs regenerate the nested balls from their seed for each rank. They do not simulate the cost of carrying one epoch into the next.

No node needs to know a position. Suppose shells through depth $r-1$ exist. Sites there propose one child per unused port. From every ancestor two shells back follow distinct outward labels $p,q$ on different axes. Tell its children to identify their proposals for the words $pq$ and $qp$. For a target with several parents, any two last letters can be deleted together leaving such an ancestor. Thus **every pair** of proposals already meets through an established two-hop path. Elect the parent with smallest last label, create one child, and connect all the other parents. Reversal fills the inverse ports. There are no further identifications in the free Abelian class. This proves the construction by induction, including uniqueness when there is only one parent.

In [local.py](local.py) integer IDs are opaque handles and set comparisons audit the cliques. The graph construction needs both a common ordering of labels and the ability to create links after exchanging local messages. LAW-0426's information constraint still applies. In [growth.py](growth.py) a separate implementation instead canonicalizes words. Both compute 13, 2,965 and 6,017 sites at depths 6, 38 and 16. Both test three permutations (seeds 440, 17, 3). Sums commute, and request order within a completed layer does not enter the equivalence of proposals. This tests fair permutations with barriers. A physical barrier, distributed termination, seed return acknowledgment, work of growth, precision and storage all cost resources. Returning fractions at remote sites to a seed controller would require messages. Here the seed only needs the sum of arrivals **at the seed** with completed depth tags. Infinite non-promotion is a limit, never a finite stop announcement.

## Analytic selection

For closed paths of $2n$ steps the probabilities are

$$
p_1={2n\choose n}4^{-n},\quad p_2={2n\choose n}^2 16^{-n},\quad
p_3=\frac{{2n\choose n}}{36^n}\sum_{k=0}^n{n\choose k}^2{2k\choose k}.
$$

Group opposite steps into equal counts and sum multinomials. Odd returns vanish. On the unweighted graph the static diagonal satisfies $2dK_{00}=1+S_d(\infty)$ whenever finite. The rule demands a transient graph with sufficiently few repeated visits.

|Active pairs|Previous sum|Crossing sum|Promotion|
|---|---:|---:|---|
|1|0.875|1.1875|Hop 6|
|2|0.9993556434|1.0158898281|Hop 38|
|3|0.4348579077 through hop 64|Entire sum below 0.754536|Never|

For rank three integrate $(\sum_i\cos k_i/3)^{2n}$ over the Brillouin cube with normalized measure. Translation by $(\pi,\pi,\pi)$ on the torus doubles the contribution from the nonnegative half. There $1-\cos k\ge2k^2/\pi^2$ bounds the integrand by $\exp[-4n|k|^2/(3\pi^2)]$. Extend to the entire Gaussian. This gives $p_3\le 2(\sqrt{3\pi}/4)^3 n^{-3/2}$. The tail after 32 terms is at most 0.319678 by the integral test. [Z3](solver.log) checks the crossings and final bound with $\pi<355/113$. It assumes the analytic envelope.

Choosing the nonzero coordinates, signs and positive parts gives ball volume $\sum_i2^i{d\choose i}{R\choose i}$. At three pairs this is $(4R^3+6R^2+8R+3)/3$. Expanding about the two extrema of the Fourier integrand gives $p_3\sim2(3/(4\pi n))^{3/2}$ by the same Gaussian domination. Hence both volume and spectral dimensions tend to three. Doubling slopes at 128 are 2.991490 and 2.995778. Their finite-scale errors from the exact limits are 0.008510 and 0.004222. Exact enumeration has zero sampling uncertainty. No observational error bar follows.

## How easily does three disappear?

* **Change the threshold.** Both lower ranks recur. Every finite threshold above the actual rank-three sum (about 0.516386) also selects three. One is a chosen return budget. No inference selects it.
* **Keep all spatial paths.** Count idle records with probability $q$ at each step. Geometric residence gives $S'=(1+S)/(1-q)-1$. At $q=1/3$ promotion follows already from the first 32 terms, since 1.5 × 1.434857 − 1 exceeds one. At $q=1/2$ every finite rank promotes. Thus the operational definition of a tick matters.
* **Keep the same direction marginals without waits.** Reverse the last hop with probability 2/3 and share the remainder over the other ports. Uniform launch preserves uniform marginals. Two and four hops already give $S\ge2/3+4/9>1$ at every rank. Correlations defeat the rule.
* **Use just one walker.** The chance of one more promotion at rank three is $1-1/(6K_{00})=0.3405373$. The locked rule uses exact fractions and a permanent record of cumulative traffic.

Random work order does not make an intrinsically random geometry. This selects a rank inside a supplied family of lattices. It assumes the commutation law, an origin, a move count, common port vocabulary, packet arithmetic and a rule for new links. The propagation law acts on the resulting graph. A single autonomous thermodynamic law generating all these resources remains open.
