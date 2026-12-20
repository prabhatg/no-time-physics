# Can anonymous clocks survive an actual bulk?

[Frozen design](bulkplan.md) · [Evaluator](bulk.py) · [All outcomes](bulk.log) · [Previous two-line failure](../LAW-0366/untag.md)

**Qualified recovery.** Two streams can be extracted from the completed order with high probability under a rate and geometry assumption. Identifying them was easier than measuring spatial separation. The predicted 90% joint score failed on two of the three primary high-rate cells. This independent challenge used the old relay design and the suggestion to inspect local incomparability. No primary numerical scores were shared.

## Rule

For each event u, let I(u) denote all events incomparable with it. Let h be height, counting vertices in a longest chain, with h(empty)=0. Remove all u with

$$ |I(u)|-h(I(u))>k $$

in one simultaneous pass. This measures how many of u's incomparable neighbors must be removed to form a chain. Height here identifies candidate stream membership. The [0340](../LAW-0340/README.md) use of height as a duration estimate failed. Recompute incomparability on survivors, require a connected bipartite graph and infer its two colors up to interchange. Inside each color every pair is comparable. Require two minima and choose the one with more incomparable neighbors, rejecting ties. Alternate the first future event on the opposite chain, discarding one warm-up return before eight scored returns. This uses a finite cut, a dimensionless rejection parameter and future access. It cannot launch apparatus autonomously at the chosen minimum. In the small evaluator, topological tie choices cannot change the computed height or a successful receipt, since a recipient chain is totally ordered. The coloring and earliest projection code adapts [0366](../LAW-0366/untag.py).

[Rideout and Wallden](https://arxiv.org/abs/0810.1768) discuss spacelike distances using causal relations in sprinklings. [Ibrahim and Bombelli](https://arxiv.org/abs/2611.09056) study dispersion of longest chains in the context of geodesic deviation. We assume two high-density physical streams embedded in a four-dimensional sprinkling. This substantially narrows the inference problem. No priority claim.

## Exact recovery certificate

Generate flat conformal coordinates with scale $a(t)=(1+t)^p$, light speed 1, horizon $T=1.25$, and separation $d=1/16$. Stream points arrive independently on the two comoving lines at rate r per proper time. Add an independent uniform-in-proper-volume Poisson process with mean M over the entire strip specified in [the plan](bulkplan.md), including arbitrarily small distances from either line. Its time density is proportional to $a^4$. Time and coordinates are hidden from the rule. At large r a full matrix can have over a trillion entries. We prove the identical rule succeeds for each certified realization as follows.

1. For any line event, all the incomparable events on the other line already form a chain. The deficit is at most the number of incomparable bulk points. For each bulk point at time s and distance R from a line, times of incomparable events there form the interval $(s-R,s+R)$. If the maximum interval overlap at either line exceeds k, mark unresolved (crowd). This sufficient check needs only the clutter. On failure we skip generating the independent line arrivals.
2. For each bulk point consider points of each line within $\min(d/2,R)$ in conformal time, using the respective distance R. They all belong to its incomparable neighborhood. Every point of one such set is incomparable with every point of the other. A chain omits at least the smaller set's cardinality. Require both counts above k, else mark unresolved (near).
3. Require each line to occupy every bin of width d/2. Opposite colors then connect within and across adjacent bins. Sorting either inferred chain gives exactly the generator's ordering after at most one swap. With these three checks, the two streams and only those streams are retained. The rest of the score uses that proven equivalence, generating all stream times by Poisson counts and normalized exponential spacings. All unresolved cases count as misses in this conservative score. A failed certificate does not prove failure of the intrinsic rule.

**Analytical control, added after scoring.** Write $F_j(t)=\int_0^t(1+z)^j dz$ and $Q_k(m)=\Pr(\mathrm{Pois}(m)\le k)$. The probability of an unresolved certificate is at most

$$
 2M[1-Q_{k-1}(m)] +
 M\left[\frac{4\pi(k+1)(k+2)(k+3)}{3(rd)^3}+2Q_k(rd/2)\right]
 +80e^{-rd/2},
\qquad
 m=M\left(1-\frac{F_{4p}(T-\sqrt{2}d)}{F_{4p}(T)}\right).
$$

The overlap maximum occurs immediately after a left endpoint. Conditional on one Poisson point there in the sense of the Poisson insertion identity, the others form the original process. Their mean coverage at any fixed time is bounded by placing each interval of length 2R against the right boundary where the time density is greatest. This maximal mass is concave in length, and $E R^2=d^2/2$ for either endpoint, giving the bound m by Jensen. Sum over both lines' interval starts. For the second term any window on a line, even truncated at a boundary, has mean at least $r\min(d/2,R)$. Two half-ball volumes together bound the near-region integral by a full ball. Integrate $4\pi R^2Q_k(rR)/d^3$ from zero to infinity and use the gamma integral term by term. Outside radius d/2 use the constant tail. The last term covers all 80 line bins. Independence of the failure mechanisms is unnecessary.

At r=200000, M=256 and k=128 the resulting upper bounds are .001207, .001207 and .001258 rounded upward in host order. The log uses floating tails, including underflow for negligible terms. The analytical bound concerns **stream recovery only**, prior to launch selection and metrology.

## Three different readings

On the inferred emitter chain let $C_i$ count events after emission through return i, $N=\sum C_i$, b the start after warm-up, e the last return, and $P=F_p(e)-F_p(b)$. The evaluator alone knows physical times.

* Duration estimate $N/[8(3C_1-C_2)/2]$ targets $P/[(e-b)a(b)]$ within 3%. This uses the first two bin averages to extrapolate scale. For ideal periods on the quadratic host the initial scale estimate is biased by $-2(2d)^2/3$. Also check every individual period against 2d within 1%.
* Prompt radar estimate $C_1/(2N)$ targets $[F_p(b+2d)-F_p(b)]/(2P)$ within 1%. The observed return includes waits.
* Let W count opposite-chain events incomparable with measured return four at time u. Estimate **instantaneous spatial separation** in duration units by $W/(2N)$ against $da(u)/P$ within 1%. At a fixed interior time the mean width count is $r[F_p(u+d)-F_p(u-d)]$. Dividing this expression by $2rd$ gives $a(u)$ on the first two hosts and $a(u)+d^2/3$ on the third. The selected u depends on arrivals, so this fixed-time formula is motivation only. The actual scores include the selection. This reading uses a spacelike neighborhood instead of a light-return count in its numerator. The same denominator, stream rate law and inferred lines make these correlated measurements.

Counts of passes out of 256 per cell, individual 99% exact binomial intervals for the joint score. Each trial must pass all four tests for joint success. The [log](bulk.log) includes the other intervals, resolved RMS and failures.

|p|r|M|Unresolved|Ties|Periods|Duration|Radar|Spatial|Joint|Joint interval|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
|0|200000|256|0|1|255|255|231|220|199|.704–.841|
|1|200000|256|0|0|256|255|241|240|226|.822–.929|
|2|200000|256|0|1|255|253|243|250|238|.878–.964|
|0|20000|256|46|2|208|141|87|64|30|.071–.178|
|1|20000|256|4|1|251|184|121|103|48|.129–.258|
|2|20000|256|2|2|252|159|105|147|47|.126–.254|
|0,1,2 each|200000|4096|256|0|0|0|0|0|0|0–.0205|

At high rate and M=256 the count threshold of 90% failed on p=0,1. Only the flat case excludes 90% by the displayed interval. At low rate all unresolved events are near misses of the separation certificate. At extreme clutter they are all crowd failures.

**Direct calculation from raw shuffled relations.** For 128 smaller flat orders each, r=256, k=8 and M=0,8,128, the exact pair was recovered 128,43,0 times. Successful eight-return sequences numbered 122,41,0 with six and two degree ties in the first two cells. No false complete sequence occurred. At M=8, 118 of 1046 bulk events escaped deletion. At M=128, 37404 of 82154 true line events were lost. Raw orders demonstrate genuine failures as well as successes.

**Exploratory rescue.** After the crowd failures, increase k to 1536 and r to 800000, keeping M=4096, using 96 new trials per host with seed 367046. Joint scores were 91,96,96, including five unresolved near cases on the flat host. Individual joint 99% intervals are [.859,.989], [.946,1], [.946,1]. Both cut and dose changed. This does not repair the original forecast.

## Adversaries that survive

A finite stream event away from all other light cones can move into the bulk by a small amount while keeping every comparison. Its incomparability deficit and the entire decoded record remain unchanged. Both types have positive probability in open neighborhoods under the mixture model. Thus no deterministic order rule guarantees exact identification in every finite realization. Symmetric lines can also be exchanged by an automorphism. A degree tie deliberately fails.

Uniform rescaling of all lengths and durations by c, proper stream rates by $1/c$ and bulk intensity by $1/c^4$ preserves the entire comparison law. Even relative readings change if a conformal rescaling by f is accompanied by position-dependent rates divided by f and $f^4$. A hidden proper dwell increases the radar return while leaving the whole spacelike relation of the existing event set unchanged. At large rates on a flat host an extra conformal delay δ on the first leg alone gives a relative prompt distance error approaching $\delta/(2d)$ for the same realized total denominator. The protocol assumes prompt first receipts. Under independent binary thinning of a stream the visible rate is the physical rate times its success probability. Unknown changes in that gate can mimic rate changes. The qubit dynamics elsewhere in this study are not inferred from this independent host.

The order supplies relative counts. Generation supplies a spacetime metric, reference worldlines, both sampling laws, a cut and ideal propagation. No seconds or meters follow. A fundamental metric reproducing all these records remains admissible.
