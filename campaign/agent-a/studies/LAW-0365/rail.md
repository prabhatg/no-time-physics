# What builds the clock?

[Predeclared update after B #771](supplement.md) · [Event sampler](rail.py) · [All outcomes](rail.log) · [Independent obstruction and relay](railreview.md) · [Calibration stress test](optical.log)

## Three distinct resources

Use a finite 3+1 spatially flat patch, conformal coordinates for generation and $a(t)=(1+t)^p$ with p=0,1,2. Place two independent Poisson streams of marked worldline events on **supplied comoving chains**, coordinate separation $d=1/64$, rate r per proper time. This extra apparatus has singular support relative to the bulk volume process. It is not an algorithm to discover comoving chains in an unmarked sprinkling. Supply a launch at t=0. A leg reaches the first causally accessible opposite mark. For an epoch t its wait beyond the null boundary satisfies
$$
 \Pr(W>w\mid t)=\exp[-r\int_{t+d}^{t+d+w}a(z)dz].
$$
There is no need to communicate t or W to the reader. A full relay floods covering edges with a classical launch identifier and starts the return at first receipt. In a locally finite causal interval a saturated path exists between any two comparable points. The detector can use the earliest reachable mark even though knowing the shortest path length would require inspecting the interval. This convention minimizes arrival on the recipient chain, then permits a shortest covering path. It does not minimize the hop count at the expense of arrival. Cover access, zero processing delay, flood traffic, de-duplication, aligned tags and memory are strong physical assumptions. A receiver seeing only anonymous detections has no such guarantee.

* **Direct, one link per leg.** Even if no bulk mark intervenes, another source event in $(t,t+W)$ obstructs the link. Every later opposite mark then has an intervening comparable event as well. The [independent proof](railreview.md) gives all 64 direct legs probability at most $2^{p/2-64}\le 2^{-63}$ at **any** r. Direct hopping does not become a dependable rail as density increases.
* **Relay.** In flat space one round trip is $2d+X+Y$, X,Y independent exponential at rate r. Mean bias is $2/r$ and variance $2/r^2$. Couple to two fixed unit exponential draws divided by r. Then both legs converge to d almost surely as r increases. [Lean](Selection.lean) checks the averaging and limit step given leg convergence. A union bound extends to finitely many bounces. A cheaper marked-only broadcast succeeds whenever every direct leg's open interval is bulk-empty, even if intervening source marks must relay. The analytic miss bound concerns timing and access alone.
* **Counts without timing tags.** A count with mean proportional to $a^4\Delta^4$ cannot distinguish an unknown conformal bin width from expansion. There is no identified H, radar return or equal-step calibration here. A pre-marked prompt echo and known shape would change this. [Exact rivals](rival.md) change total duration by 10.16% at equal records with variable intensity, or change the radar fraction while preserving total duration. A quarter-phase reading defeats another matched rival. A fundamental metric can reproduce the entire recording process.

## What was actually simulated

[Code](rail.py) samples the two first-arrival streams via inverse integrated hazard. Conditional on the arrivals, extra source marks in each obstruction window have Poisson means given by the source integrated hazard. These intervals lie outside the waiting regions defining the arrivals. The disjoint open leg diamonds have independent bulk counts. The code integrates their means using a unit rest diamond, boosted so the time at normalized longitudinal coordinate z and slice u is $t+(d+W)u+dz$. The flat count factor is $10^{12}[W(2d+W)]^2$. The rest-frame spatial disk gives a normalized polynomial integral of $a^4$. The 12-point rule on each half-slice is exact in real arithmetic for the tested powers. This samples the statistics needed for obstruction and earliest reachability. It does not simulate router latency or packet loss. A **separately marked** Poisson clock tally with the same unit dose is excluded from the routing medium. Including more bulk obstructions can only reduce direct success. The marked chains themselves have expected O(r) events in unit proper time, a separate expense.

Take 32 successive pairs. For the tally use fourth roots of counts X in the 32 emitter diamonds and extrapolate scale endpoints from the two nearest centers as in [0364](../LAW-0364/count.md). A reader assumes equal conformal steps. Its duration ratio is mean X divided by extrapolated initial X. Its radar fraction is the first 16 roots summed over twice the sum of all 32. The hidden targets are proper duration divided by the actual total conformal span and initial scale, and half the proper return at conformal .5 divided by total proper duration. Assigning the 16th return to a separate synchronized prompt echo is the reader's ranging prediction. The independent echo is an ideal **target**, not another simulated receiver. This tests the assignment error, not busy hardware. Finite transponder dwell remains ambiguous.

For the rescaled wave, linearly interpolate the inferred root profile. Integrate it to the fourth power with weight $6u(1-u)$ on every pair to get $\widehat H_{ij}$. The [0364 recurrence](../LAW-0364/return.md) uses $H/\widehat H$, drives $t^6,t^8$ at momenta 0,4 with and without $2a''/a$. The evaluator supplies the true nonuniform nodes in units of achieved span, trapezoid weights and, when enabled, the potential. The record reader supplies only the correction. Compare on the identical numerical grid. The direct residual is $H/\widehat H-1$. Neither continuum discretization errors nor finite single-wave noise are included.

|p|r|Relative tick bias|Relative tick variance|All relay checks /2048|Marked-only certified subset /2048|
|---|---:|---:|---:|---:|---:|
|0|10⁴|.006394|2.054×10⁻⁵|2|0|
|1|10⁴|.004404|1.088×10⁻⁵|217|0|
|2|10⁴|.003158|7.556×10⁻⁶|713|0|
|0|10⁷|.00000639|2.056×10⁻¹¹|2048|2046|
|1|10⁷|.00000440|1.084×10⁻¹¹|2048|2031|
|2|10⁷|.00000317|7.568×10⁻¹²|2048|2031|

The strict direct rail scored zero completed launches in every cell. The externally ideal rail scored 2048 in each host. The high-rate full relay's per-host 99% exact lower confidence bound is .997416. For the two 2031 marked-only subsets it is .985016, below .99. These subsets are sufficient, not necessary. At high r the radiation and matter RMS direct residuals were .0414% and .1204%, duration errors .0394% and .0745%, radar errors .00289% and .00199%, maximum of four drive RMS errors .00902% and .02957%. The 1% decision includes every tick. None of the tests fits response parameters. Sum-of-squares loss in .01 units on the seven downstream readings was .003577 and .023348 vs .003469 and .023447 for ideal. Missing clocks remain unresolved, never given ideal downstream scores.

## Irreversible decisions along the path

The preceding estimate uses a completed record. The [primary design](protocol.md) also tests decisions **before** transmission ends. In each strip two private earlier diamonds give $K_{-1},K_{-2}$ at the local rail. Their predicted occupancy for this strip is $\max(0,2K_{-1}-K_{-2})$, removing linear lag in the mean away from clipping. Keep each event with probability capped at one, using m divided by one plus this prediction. An independent rail supplies end calibration F,L from previous bin centers, extrapolated to the actual endpoint. For $W_j=\int_{I_j}6t(1-t)a^4dt$ and retention $p_j$, the high-flux mean coefficient divided by the conformal target is
$$
 \frac{a(0)a(1)}{F L}\sqrt{\frac{m/c}{\sum_j W_j p_j}}.
$$
Here c denotes flat counts per bin, separate from light speed. The detector receives no W. The evaluator measures the response of this piecewise constant thinning model conditional on the pilot. A full spatial patch would require the controller to broadcast its decisions early enough. This follows a tagged ray, not every path in an unknown geometry.

|64-bin host|Passes c=64, forecast|Passes c=65536, lag|Passes c=65536, forecast|High-c forecast amplitude bias|
|---|---:|---:|---:|---:|
|Static|41|2048|2048|+.0022%|
|Radiation|117|0|2048|−.0700%|
|Matter|223|0|2048|−.3056%|
|Contracting continuation|0|4|12|+14.10%|

Each denominator is 2048 launches. [Logs](optical.log) include 32 bins and exact intervals. All low-c contracting trials were unresolved, coded −1 for absent loss. The initial script tried an empty quantile there. It was fixed to report the missing cell, keeping its failed launches and seed. The hostile continuation agrees with radiation through the halfway mark. All earlier decisions and readings match exactly using shared early randomness. Even the clipped exact-density oracle has a +14.24% full-ray error there, since the target exceeds available local density. An ideal unclipped correction requires adding events.

**Fixed, running and nested floors.** For exact successive rates 32 and 8, a fixed admissible prior floor of 8 gives (8,8). A fixed floor of 16 clips to (16,8). A running minimum gives (32,8). Keeping independent uniform priorities forever permits querying the earlier sample at 8 after the drop, deleting on average 24 earlier events per exposure. Early physical records cannot thereby be revoked. Under the same priorities the nested counts at 32 and 8 have covariance 8. If the raw mean obstruction count is 32 the probability of a newly empty cell on lowering to 8 is $e^{-8}-e^{-32}$. Storing all histories is useful for analysis and does not supply a single irreversible emission history. [Z3](gates.py) checks the prefix witness and finite covering paths through eight events.

**Exploratory transfer.** [Coupled reader](coupled.py) replaces the two earlier ideal bins with two private marked-chain relay bounces at each of 65 stations. Each station is armed two nominal periods plus a margin before its scheduled crossing. Count and forecast locally, losing the launch if any required reception is late. This adds station placement and a schedule, so it does not solve synchronization. At high rate both margins pass 2048/2048 per host. With margin .00005 the sparse devices all miss a deadline. With margin .002 their joint amplitude successes are 826, 1038 and 1155. [Log](coupled.log). A new narrow lens can defeat even the complete tagged past at finite dose. See the [information limit and attainable estimator](rival.md) for a smoothness-dependent rate and an explicit 50.032% success ceiling on one of two adversarial hosts.
