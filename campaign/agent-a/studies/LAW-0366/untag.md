# Recovering two anonymous worldlines

[Frozen protocol](untagplan.md) · [Code](untag.py) · [All intervals and misses](untag.log) · [Agent B #773, part 3](https://github.com/prabhatg/no-time-physics/pull/773)

An observer with the completed order can identify the two chains and estimate two dimensionless readings on a special host. One additional event can destroy the answer. This is a separate host from the loaded gas.

## The rule

Join incomparable events. Require this graph to be connected and bipartite. Starting with any vertex, alternate colors on edges. Every other vertex has its color forced by a path. Swapping both colors leaves the partition unchanged. Within each color every distinct pair is comparable, so each class is a chain. When the order really came from two worldlines, their membership is such a coloring and hence is recovered exactly.

Require two minima. Choose the one with more incomparable neighbors, failing on equality. At each step choose the earliest future point on the other chain. It is unique if it exists, since predecessor count strictly increases along a chain. Skip a warm-up round trip and retain the next 32. Count emitter events after each departure through the corresponding return, giving $C_1$ through $C_{32}$. No label, coordinate, event intensity, start mark, distance or auxiliary tally is given to the reader. All choices are invariant under relabeling. The selector still requires spacelike and future information. It cannot tell either endpoint to start emitting at the minimum using only its past. Finite orders admit a path of covers to each selected receipt. Timely delivery on such paths, memory, flooding and duplicate suppression would be additional physical requirements.

[0340](../LAW-0340/README.md) found that a longest-chain clock missed its target at mean 4096. Here both chains must jointly account for every point. [0365](../LAW-0365/rail.md) supplied two tagged lines and a marked volume tally. We remove those labels and that tally, and restrict the host to the lines themselves. The direct-link obstruction still applies. The underlying mathematics is familiar. See [Pouzet and Zaguia](https://arxiv.org/abs/2112.02633) on orders of width two and [Knuth and Bahreyni](https://arxiv.org/abs/1005.4172) on earliest projections onto observer chains. The test here combines reconstruction, anonymous launch selection and a finite-dose calibration. No priority claim.

## Distinct targets

Use the earlier three conformal hosts $a(t)=(1+t)^p$, $p=0,1,2$. Generate a pair of comoving lines separated by $d=1/64$ with independent Poisson events at constant rate r per proper duration from 0 to 1.25. Write $F'=a$ and let b and e be the post-warm-up start and final receipt. Only the evaluator sees them. Put $P=F(e)-F(b)$.

* **Time.** Test every period relative to $2d$. Separately, predict $P/[(e-b)a(b)]$ by average count divided by $(3C_1-C_2)/2$. The denominator extrapolates the first two bin averages to the start. Even in the infinite-rate limit the quadratic host has a calibration offset of $-2(2d)^2/3$ in initial scale, obtained by averaging the quadratic over adjacent bins.
* **Radar.** Predict $[F(b+1/2)-F(b)]/(2P)$ by the first 16 counts summed over twice the total count. This tests the assignment of a fixed ideal echo to a realized receipt. A third reflector is absent. It is a radar fraction in units of total proper duration, with light speed one. It gives no independent spatial unit.

Each threshold is strict 1% relative error. Joint success requires all three. Results per 2048, including failures to choose the emitter, follow. Intervals are individual exact 99% binomial intervals for the compressed experiment.

|p|r|Ties|Periods|Time|Radar|Joint|Joint interval|
|---:|---:|---:|---:|---:|---:|---:|---|
|0|10⁴|58|1|165|1172|0|[0,.002584]|
|1|10⁴|49|272|145|1225|14|[.003047,.013063]|
|2|10⁴|39|865|177|1278|45|[.014503,.031746]|
|0|10⁷|0|2048|2046|2048|2046|[.995480,.999950]|
|1|10⁷|1|2047|2047|2047|2047|[.996378,.999998]|
|2|10⁷|1|2047|2046|2047|2046|[.995480,.999950]|

**Exploratory after scoring.** For the actual nearby reflector use $C_1/(2\sum C_i)$. Compare with half the actual first proper round trip divided by P and separately with a prompt return at $b+2d$. In p order the sparse runs pass 267,274,277 for actual returns and 261,262,292 for prompt. Both tests pass 2048,2047,2047 at high rate. All denominators remain 2048. Unknown turnaround delay can mimic extra distance.

## Verification and cost

Raw shuffled orders at r=512 on the flat host gave 238 complete trials, 17 degree ties and one disconnection in 256. All 255 recovered partitions and 15,708 inferred hops agreed with the hidden lines. Add a single anonymous point at time .5 midway between lines. Now 255 trials have an odd cycle and one is disconnected. If each line has a point within $d/2$ of .5, those points and the insertion are mutually incomparable. This occurs with probability at least $(1-\exp(-rd))^2$ for these hosts. Increasing density makes this attack stronger.

The high-rate orders average 25 to 69.27 million events. We compress as follows.

1. Draw each first arrival by inverting the integrated intensity. If they are incomparable, the degree of either is one plus the number on the opposite line between its first event and the first line's null threshold. Draw those Poisson increments before choosing a side. The initial receiver search then starts at the end of its sampled window. The return search starts beyond the other sampled window. A missing minimum or a truncated return fails.
2. For each later emission t, sample first recipient u beyond $t+d$, then first reply v beyond $u+d$. In each case the increment of F measured from the threshold is an independent exponential of rate r. The emitter count is **one** plus a Poisson draw with mean $r[F(u+d)-F(t)]$. The final gap from $u+d$ up to v has no interior events. Sampling a free Poisson count through v would miss this conditioning. All tested intervals use fresh increments.
3. If each of 160 bins of width $d/2$ contains both colors, opposite colors within a bin and in neighboring bins connect the entire graph almost surely. Therefore subtract at most $320\exp(-r/128)$ from a compressed lower bound for untested connectivity, without assuming independence. This is below $3.77\times10^{-32}$ even at the lower rate. The log reports base-ten exponents because the original high-rate bound underflowed. No simulated failure was dropped.

## What remains invisible

Two synchronized identical finite streams admit an automorphism exchanging the lines. No invariant deterministic selector can name a single emitter there. The degree tie criterion is conservative and may also reject asymmetric orders.

Uniform dilation of the metric by a length factor k with proper event rate divided by k preserves every order and rescales physical durations and ranges. Even relative inference needs a rate law. Starting from the flat host, set $a(t)=1+t$ and let the proper event rate be $r/(1+t)$. The entire order distribution is unchanged. The duration ratio becomes $1+(e-b)/(2(1+b))$ instead of 1, and the prompt radar fraction acquires a factor $(1+b+1/4)/(1+b+(e-b)/2)$. The trials assume constant proper emission, a fixed comoving pair, a finite cut and ideal relay timing. A fundamental metric generating the same records is allowed throughout.
