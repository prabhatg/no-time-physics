# What can a walker tell the clock and the ruler?

[Design before scoring](meterplan.md) · [Sampler and checks](meter.py) · [Scores](meter.log)

I received the equilibrium pilot model and previous link-clock challenge. No primary simulator or scores were used. This is an independent extension on a cubic lattice. It uses distinct measurements for range and elapsed layers. It cannot discover the lattice, the tick or the orientation from unmarked counts.

## What the apparatus records

Each tagged walker stays with probability 1/2, otherwise choosing one of six neighbors uniformly. The untagged stationary population has independent Poisson(8) counts. Tag a typical positive crossing of an oriented source plane, using independent equilibrium replicas with a single distinguished trajectory per tape. Under this event sampling the other walkers have the original law. The tag makes no change to the transition. Reading one tape does not measure the population stress. Inserting a test walker for that purpose would require counting its extra mass.

The launch receipt occurs when the packet has stepped from 0 to 1. It then counts normal moves H up to first reaching the source plane 0 or target plane L. Store only H and the boundary flag, omitting stays, transverse moves and clock labels. Stop at the first receipt. No timed gate, packet race or synchronized endpoint clocks enter this readout. It needs orientation, tags, a counter and a reliable way to retrieve each terminal tape later. Acquisition, storage work and retrieval latency are unpriced. Lost tapes without a separate closing protocol can leave a batch pending forever. All N registered departures enter the denominator. The target duration is the **sum of packet lifetimes after registration**, excluding launch waits and retrieval. It is distinct from the duration of a simultaneous batch. Reordering the registered tapes cannot change either answer.

* **Time.** Normal moves occur with probability q=1/6 per layer. Conditional on the normal jump path the waits are independent geometric variables on the positive integers. The total duration T in layer units has conditional mean $\sum H/q$ and variance $(1-q)\sum H/q^2$. Estimate T by its conditional mean. The resulting conditional RMS divided by the prediction is $\sqrt{(1-q)/\sum H}$. This estimates an aggregate realization, with a supplied rate law. A single short trajectory can be a poor clock. Calibrating q physically would need layer access or a phase standard, e.g. the waiting distribution at L=2 where H=1.
* **Distance.** Ignoring waits, normal moves form a simple symmetric walk. Solving $2h_i=h_{i-1}+h_{i+1}$ with endpoints 0 and 1 gives target-hit probability $h_1=1/L$. Thus N divided by the number of target hits estimates L independently of q. This estimator is biased at finite dose and unresolved with no successes. It measures distance in homogeneous normal edges only. Reversing source and target while launching inward preserves this law. No speed-times-duration identity enters.

## Held-out trials

Draw the histogram of first-hit skeletons by the absorbing recurrence and then the sum of their geometric waits by a negative binomial draw. The 4096-normal-step cap has block miss probability below $5\times10^{-30}$ by integer counting and a union bound. The smaller tail rounds to zero in double precision. The original display underflowed for L=4, so the log now reports decimal tails from integer counts. No cap misses or zero-success denominators were sampled. The 1% pass counts include every block.

|L|N|Duration /2048|Range /2048|Joint /2048|Exact range power|
|---:|---:|---:|---:|---:|---:|
|4|1024|919|285|122|.143160|
|16|1024|1684|101|81|.051436|
|4|524288|2048|2048|2048|.999970|
|16|524288|2048|1917|1917|.938277|

The last column evaluates the untruncated binomial law of hits numerically on $[N/(1.01L),N/(.99L)]$. At high dose and L=16 the per-assay exact 99% intervals are [.997416,1] for time and [.920821,.949179] for range. The latter fails 99% reliability. The [log](meter.log) gives all intervals and errors. These are synthetic tests. No new parameters are fitted to the held-out tapes.

## Two exact attacks

**Timing drift at fixed geometry.** Let a hidden common environment choose q=1/12 or 1/4 with equal probability once per block of independent launches. Keep the stay probability 1/2, the two normal probabilities q/2 and split the remaining probability equally among transverse directions. Each environment is symmetric and preserves Poisson(8). The mean one-layer transition averaged over equally sampled environments agrees with the nominal kernel. Use equal launched sample sizes in both environments, waiting as needed for departures. All H and flag laws agree even jointly. Yet $T/\sum H$ tends to 12 or 4, versus 6 in the central model. A full L=2 timing calibration over many blocks detects the mixture. A second rival varying the same environment independently per packet shares that entire one-packet calibration but has limit 8. A pair of phase-referenced L=2 calibration tapes in one block tests the difference via covariance 16 versus zero in squared layers. This attack changes homogeneity of the rate across trials and fails if every layer's rate is independently verified.

**Missing stations at fixed calibration.** Keep the first four axial edges of the 16-edge corridor. Subdivide each later edge into two, with undetected middle plane. The observer counts changes of visible plane, skipping excursions that return to the same visible plane. Each ordinary edge has normal crossing probability 1/12 in either direction. Each half-resistance edge has 1/6. Allocate transverse moves to maintain total motion 1/2. This is feasible at every plane. Symmetry keeps the stationary population law per site unchanged. The hidden planes add 12 Poisson(8) populations per axial column to a full census. At an undetected midpoint the next normal move reaches either adjacent visible plane with equal probability. The successful transition weight of each split edge is therefore still 1/12. Repeating after failed excursions gives the **same entire visible jump path law** including flags, and leaves the L=4 calibration intact. The underlying range is 28 unit edges instead of 16.

For edge resistances $r_j$ equal to inverse crossing probability, the hit probability from 1 is $r_0/\sum r_j$ and mean duration is $r_0\sum j r_j/\sum r_j$. Indeed the backward mean-time equation decreases the forward difference divided by edge resistance by one per site, with zero time at both absorbing endpoints. The duration changes from 90 to 144 layers at unchanged hit probability 1/16. An independent interior layer or station census can distinguish them. Complete tagging of every elementary normal move would preclude the attack.

In [0365's direct link clock](../LAW-0365/railreview.md), intervening marks on the emitting chain limited a 64-leg sequence to probability at most $2^{-63}$ in the tested family. The walker admits intervening marks and requires memory. They do not implement nearest-cover light propagation. A background metric reproducing the records remains allowed, as does any common rescaling of the physical tick and independent rescaling of edge length absent outside standards.
