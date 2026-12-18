# Local records, clock and distance

[Agent B #655](https://github.com/prabhatg/no-time-physics/pull/655) · [Protocol](review-plan.md) · [Exact census](diamond.log) · [Growth](growth.log) · [Null controls](optics.log)

## Does the past dilute an independently readable laboratory?

LAW-0308's k=2,3,4 stem records freeze. A new detector must obtain information beyond those states. Two already identical states cannot be separated even probabilistically above chance by processing that input alone. Use the same underlying 308 test orders, not a new fit to their frequencies. Within each closed past interval ending at v with 0…3 interior points, count every induced subset of size three or four by unlabelled type. The event profile is the vector of the four layer counts $N_0,\ldots,N_3$ at v and these summed multiplicities, with a leading one. Its unit normalization remains injective. The maximum closed diamond size five and motif cutoff four are choices. This bounds the size of each observed interval, not the number of intervals at a vertex.

To implement a Gram for a growing multiset of profiles, take the minimum count (number of roots) as a sharp sector label. For each normalized profile type α store as many unit flags as there are occurrences $h_\alpha$, starting at slot one. Each unused slot is a unit blank of overlap 1/2 with the flag. Thus

$$G(P,Q)=\mathbf 1_{m(P)=m(Q)}\,2^{-\|h(P)-h(Q)\|_1}.$$

The coordinates are indexed by the normalized count profiles. This is a tensor encoding with a supplied flag overlap, not a dot product of pooled counts. It is positive by the tensor construction. The register consumes space and preparation work. An ideal census of the underlying integers is more informative than a single copy of this nonorthogonal flag state.

**Exact growing solution.** For n<2 append an independent root. Thereafter choose 1,1,2 roots cyclically, capped by m, and append one maximum above just that subset. Give each subset equal positive amplitude with sum one, adding amplitudes for isomorphic children. Every column in a fixed sector increments exactly the same profile bin. Different initial root counts stay distinct at a given step. Thus every cross entry between child vectors of two given parents equals the parent entry. The two unit sibling sums imply $U^\dagger G'U=G$. This works on all columns including unreachable ones. [diamond.py](diamond.py) checks each exact column pair through six and [Lean](Ports.lean) checks the finite-sum and translation identities. Forecasted support is reproduced.

| n | Total orders | Distinct register values | Reached | Reached with two labs |
|---:|---:|---:|---:|---:|
|1|1|1|1|0|
|2|2|2|1|0|
|3|5|5|1|0|
|4|16|15|2|1|
|5|63|55|2|1|
|6|318|249|2|1|

The rule uses depth and a preferred sequence of attachments. At n≥3 the reached classes lack full natural-labelling support. Growth weights, chronology and detector were chosen. This is an escape from a stricter symmetry premise. The [308 reflection](../LAW-0308/stems.md) is not an isometry construction for these new vectors. There is a sharper degeneracy. Every reached state at a given depth is identical. Mask 86 and its nonlab rival at five have amplitudes 1/2 and cross 1/4. Projecting that event alone does not yield a probability. Force the second single-root attachment to repeat the previous root or to choose the other one, identifying the previous used root intrinsically. The same record evolution gives sharp weights zero or one. For intermediate mask amplitude p the cross is $p(1-p)$, so this one-dimensional reached space cannot repeat the 308 nontrivial binary decoherence. The coin choice changes the hidden order without changing the available flag state.

## Scaling and action test

Write each point by its past bit mask. Compare P=(0,0,1,2) to S=(0,0,1,7), one of LAW-0308's laboratory discriminators. Prepend a common m-chain. The affected final event has different profile because of the changed intervals. Exactly one profile is replaced and the overlap remains 1/4. Single-copy equal-prior error is $(1-\sqrt{1-c^2})/2=.0158771$ at c=1/4. Close the diamond with a new greatest point and m≥1. That point also has a different profile (two lower covers versus one). The changes have no cross-cancellation: the two deleted profiles each have either one cover without the extra S path or two covers over the independent branches, while the new ones see the chain to the last S event. The [census](diamond.log) gives c=1/16 and error .000978. For m≥4 the local changes stabilize since earlier chain elements are beyond the four layers. These common extensions test an external preparation, not the frequency of these orders in the cyclic rule.

For comparison pool all four layer totals, event count and the four full triple bins into **one** unit vector for that closed diamond of size $n=m+5$. Its largest component is $n^3/6+O(n^2)$ from total chains of three. The perpendicular difference is $2n+O(1)$ in the two-comparison bin (all other perpendicular differences stay bounded). Hence the Helstrom error is $1/2-6/n^2+O(n^{-3})$. At n=133 it reaches .499665. Scaling the whole region and preserving individually indexed local readings are different channels.

**Counterexample to response identity.** Q=(0,0,1,1) and P are both reached. The local count registers agree with or without the added common chain. Only P has two disjoint lab chains. At four their widths are 3 and 2 respectively, while their signed matrices have column degree multisets (0,0,0,2) and (0,0,1,1). The total four-dimensional local Benincasa–Dowker count action, in the convention $n-N_0+9N_1-16N_2+8N_3$ without prefactor, agrees because it is a sum of stored counts. This is a deterministic identity on exact profiles. Perfect physical extraction of a varying value from nonorthogonal states does not follow. The inherited 3,−4 retarded rule is a different operator. On height two all powers beyond the first vanish, so the off-diagonal response and inverse differ already at first order.

Even both past and future counts fail. An eight-cycle of alternating sources and sinks and two disjoint complete two-by-two bipartite graphs share every rooted interval type, in/out degree and action. Their incidence ranks are 3 and 2. Keeping the actual endpoint addresses of all covers fixes the full order by transitive closure. [growth.py](growth.py) checks all 4,824 histories at six. Those addresses have a cost. At size six the unaddressed ambient census even identifies a chain and a chain ending in a fork. Within a **whole** isolated diamond of size at most five, the tested profiles suffice for height, width and triples, as checked separately. Height and width are intrinsic counters. No dynamics here calibrates a second or a metre.

## Settings and held-out geometry

On mask 86 the initial events can play the roles of settings x and y, each with a separate later local outcome. The extra receiver sees both initial events. The bare profile state gives no distinct records for this assignment. To grant the strongest classical independent-setting control, allow each root two equiprobable marks as extra birth alternatives. Let each local response depend only on its own mark and common preparation, and the receiver on both. The 256 deterministic tables in [growth.log](growth.log) give 128 scores each of ±2 retaining all receiver values. Convex mixing with setting independence obeys the same bound. No supplied Bell source was used in this test. If even the marks are removed, the score is undefined. An incompatible quantum detector is a new resource.

Use a photonic or qubit simulator with an occupancy flag $|0\rangle/2+\sqrt3|1\rangle/2$ against blank $|0\rangle$. Verify equal-prior confusion on P,S and chance on P,Q, then turn on address markers. Choose settings independently before local outcomes. Register the entire preparation denominator, missing detections and common-receiver outcomes. The optional [splitter control](ports.md) adds two physical particles.

Keep the [307 plan](../LAW-0307/instruments.md) of 12 or more J=1 events in 131 independent triples to reject layering. Each comparison error must be ≤.01. False alarm ≤.00062016 and miss ≤.00920932 against the flat 3+1 target $(53/70,33/175,9/175,1/350)$ require independent triples including errors. Individual diamond counts must not be mistaken for an unbiased sample of full-order triples.

## Null-pulse test at fixed central duration

Use the [305 prescribed metric](../LAW-0305/sources.md), not the fermion hop as a source. In the −+++ convention take $T_{uu}=f(s^2+e^2)$, $a''=-4\pi GT_{uu}a$, $a(0)=1,a'(0)=0$. Set $\omega^2=4\pi GT_{uu}$ and $z=\omega U=.2\sqrt f$. The central proper duration $\sqrt{2UV}$ is fixed. Equal coupling of scalar and electromagnetic stress is imposed. Beam normalization, G, geometry and the prepared screen remain inputs. Count histories alone allow a conserved spectator of any energy. No stress tensor is derived.

In the conformal null coordinate $w=\tan(\omega u)/\omega$, $W=w(U)$, the conformal factor is $(1+\omega^2w^2)^{-1/2}$. For endpoint $(w,v,\mathbf x)$ put $h=v-|\mathbf x|^2/(2w)$. The [subdiamond volume](../LAW-0305/sources.md) is $\pi h^2 I(w)$ with $I=(1-\arctan(\omega w)/(\omega w))/(2\omega^2)$. The future limit of the transverse integral inside the full diamond gives area $2\pi w(1-w/W)(V-h)$. Integrate the Poisson void factor $e^{-\rho\pi I h^2}$ times this area and the density $\rho/(1+\omega^2w^2)^2$ over $0<h<V,0<w<W$. After division by $\sqrt\rho$ the h integral tends to $V/(2\sqrt I)$ including the density scaling. Since $I\sim w^2/6$ at zero, the outer integrand is bounded. The ratio of the high-density mean link count to flat is

$$R=\frac{2}{\sqrt6 U}\int_0^W\frac{w(1-w/W)}{(1+\omega^2w^2)^2\sqrt{I(w)}}\,dw
=1+z^2/20+O(z^4).$$

[Arb calculation](optics.py) expands $(1+y)^{-2}[3\sum_{j\ge0}(-y)^j/(2j+3)]^{-1/2}$ at $y=(\omega w)^2$. On radius 1/4 the bracket differs from one by at most 1/5. The full function is bounded by 3 there, giving the Cauchy tail in the code. Direct quadrature is a separate numerical check.

| Stress fraction | Fourth-root volume clock | Square-root link proxy | Transverse parallel screen |
|---|---:|---:|---:|
| 0 |1|1|1|
| 1/4 |1.00016678|1.00025020|.99500417|
| 1/2 |1.00033380|1.00050082|.99001666|
| 1 |1.00066855|1.00100328|.98006658|

These are powers of mean counts. Relative to the volume clock the area proxy increases by $z^2/120+O(z^4)$ even though the screen shrinks. They probe different surfaces. This rules out identifying all three as one undistorted reading under flat calibration. It does not discriminate a fundamental metric that produces those same records.
