# Why the matched-rate clock stopped

[Design](thresholdplan.md) · [Independent evaluator](threshold.py) · [Results and individual 99% exact intervals](threshold.log) · [B #777](https://github.com/prabhatg/no-time-physics/pull/777)

This is a follow-up to [0367](../LAW-0367/bulk.md). I received its geometry, code, zero score and eight-tick prediction. The new trials separate three requirements at distance $d=1/16$ and $c=1$. The two lines each carry a Poisson process of rate r. Independently sample Poisson bulk points in the box of coordinate length T=1.25 with spatial intervals $[0,d],[-d/2,d/2],[-d/2,d/2]$. The density is $M/(Td^3)$ for expected count M. The matched point is $r=32,M=320$, or one bulk event on average per four-cube of side 1/32.

## Identification without a launch

Keep an event if the number of incomparable neighbors minus their longest chain length is at most eight. Do this simultaneously on the full order. Require the surviving set to be exactly the two streams and the graph of incomparable survivors to be connected and bipartite. Both lines must be represented. This certifies membership up to global swap. It precedes all timing, including the tied-start issue.

The evaluator uses truth to accelerate the **Boolean score only**. An event on a line with no more than eight incomparable bulk points automatically survives, since the remaining incomparable points form a chain on the other line. For the other cases compute the true deficit by dynamic programming in any topological order. A successful chain omits at most eight points including the initial and final omissions, so checking the previous nine potential predecessors at each step suffices. Stop on the first prefix that already needs nine omissions or a membership mismatch. Check the accelerated answer against a separate full adjacency and longest-chain evaluator on the first two small-rate cases at each M. All 20 checks agree.

When membership is correct, an edge joins opposite events separated in time by less than d. For any adjacent pair on A, a path joining them needs a B point incomparable with **both**. Otherwise no B point bridges the corresponding cut of A, since B's neighbors on A are contiguous. Conversely, a bridge for every adjacent pair on each line connects both lines provided there is one edge. Check both nonempty singleton lines directly.

|r|Clean exact identifications per 256|99% interval|Analytic probability lower bound|
|---:|---:|---:|---:|
|32|10|.0147–.0817|0|
|48|90|.2761–.4326|0|
|64|205|.7291–.8609|.4886|
|80|236|.8685–.9589|.8821|
|96|251|.9457–.9958|.9726|
|128|256|.9795–1|.9981|
|256|256|.9795–1|.9999995|

**Poisson exclusion calculation.** For two consecutive A times $s,s+u$, the B interval that would bridge has length

$$
 b(s,u)=[\min(T,s+d)-\max(0,s+u-d)]_+.
$$

The expected number of unbridged adjacent pairs on A is

$$
 H=r^2\int_0^T\int_0^{T-u}\exp[-r(u+b(s,u))]\,ds\,du.
$$

The two excluded intervals are the open A gap and the B bridge. For $T\ge 2d$, put $a=e^{-rd},z=e^{-rT}$. Splitting at $u=d,2d$ and clipping the two edges for $u<d$ gives

$$
 H=r^2(2Td-3d^2)a^2+2a[1-(1+rd)a]+[r(T-2d)-1]a^2+z .
$$

A union bound gives $P(\text{clean identification})\ge 1-2H-2z-(rTz)^2$ by covering either empty line and the two-singleton case too. This already certifies .9 at r=81.791. It counts overlapping failures pessimistically.

|M|Bulk density / 32⁴|r=32 all genuine points kept|r=32 exact pair|r=256 all genuine points kept|r=256 exact pair|
|---:|---:|---:|---:|---:|---:|
|.125|.000391|256|6|256|252|
|.25|.000781|256|5|256|253|
|.5|.001563|256|5|256|236|
|1|.003125|256|1|256|223|
|2|.00625|256|1|256|211|
|4|.0125|256|0|256|152|
|8|.025|256|0|256|105|
|32|.1|255|0|247|18|
|128|.4|0|0|0|0|
|320|1|0|0|0|0|

Each column counts passes among 256 fresh trials per cell. The matched stream fails the 90% target **already at zero clutter**. Exact success requires clean connectivity regardless of bulk density. At the faster rate the first sampled drop below .9 is between M=.5 and 1. The individual 99% intervals at those two values straddle .9. At M=.25 and M=2 the corresponding intervals are [.9578,.9987] and [.7551,.8809]. These are sampled comparisons. An extra bulk point can help delete another impostor, so the full score need not vary monotonically. The raw preservation of genuine points alone is monotone under insertions because one new point increases chain height by at most one. At r=32, it falls from 255/256 at M=32 to 0/256 at 128, well before matched density. Both zero-of-256 outcomes at M=320 have individual 99% upper limit .02049.

## Completion and timing even with labels

Give the observer line membership, a fixed emitter and an extra launch at zero. Keep the first receiving event in the causal future, one warm-up return, eight scored returns and no extra electronics delay. The forecast references physical inter-return times known only to the evaluator. Independent Poisson increments give one exponential wait per leg. For window W the exact completion probability is

$$
 P_{\rm close}=F_{18}(r(W-18d)),
 \qquad P_{\rm precise}=[F_2(.02rd)]^8
$$

where $F_j$ is the unit-rate gamma CDF with shape j, zero on negative arguments. Precision is the probability that **every** scored period is within 1% of $2d$ with unlimited observation. These are marginal requirements and the probabilities must not be multiplied. The [earlier calculation](../LAW-0367/scaling.py) already had this precision law. The new controls separate it from the cutoff.

|Requirement|Probability at r=32|r for .9|
|---|---:|---:|
|Close by 1.25|2.482×10⁻⁷|188.849|
|Close by 2.50|.99999697|17.168|
|Eight precise periods|1.356×10⁻²⁵|5062.483|

At r=32 the 16,384 forced-launch preparations gave zero short completions, all long completions and zero precision successes. At 4096 and 5120 the observed precision fractions were 12133/16384 and 14839/16384. Moving the window rescues arrival, while the two positive waits per period still prevent precision. In the original launch protocol the actual emitter starts later and could be either line. On any tagged realization the first-receipt map is nondecreasing in launch time. Thus twice the fixed-emitter zero-launch probability upper bounds original closure with correct membership. The original zero result was expected from the window alone.

The [boosted-diamond law](../LAW-0362/rapid.md) $e^{-|\eta|}$ concerns a volume fraction in relative motion. These lines have zero relative rapidity throughout. Their identification and timing still vary strongly with exposure, the spatial separation and Poisson exclusions. A separately calibrated metric and rates generate all these records. No inference of absolute duration, distance, or their ontological status follows from a threshold.
