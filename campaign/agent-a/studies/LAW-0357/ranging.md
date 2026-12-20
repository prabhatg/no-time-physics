# Can an order observer read both daughter speeds?

[Design and exploratory extension](rangeplan.md) · [Reproducible geometry and readings](ranging.py) · [Scores](ranging.log) · [Prior overlap law](../LAW-0355/order.md)

**Independent instrument challenge.** The source hypothesis was a neutral two-body decay with collinear opposite outgoing tracks. I received the request to stress the reader near β=.9983 before scoring. No force, mass, wave or time-series results were used to construct these instruments. I used the earlier flat limit of the two-cone formula and adapted the co-axial disk integration. The tests ask whether a separate recoil record is available. They cannot generate a decay or its gravitational coupling.

## Two ends of one experiment

Take O at the decay and B on a continuing inertial reference line defined by the parent rest frame. B is a reference mark, not the survival of the parent. Condition on N uniform events in the 3+1 chronological diamond O,B. In host units the generator places a rest witness C at .367. It puts each final daughter mark E at .425 and an intermediate mark M at .2125. Marks are supplied and excluded from the random population. The two arms are collinear, with signs identified by the instrument. Each mark C is spacelike to E. The inverse requires no coordinates of these marks or simultaneity tag. It takes the identities, incidence counts, a flat four-dimensional volume law, the rest-line assumption and straight propagation between track marks.

Write [A,D] for the fraction of events strictly between A and D. Durations and lengths below are normalized by the unknown O,B duration and by c times that duration, respectively. The **past clock** reads
$$
 \tau=[O,E]^{1/4},\qquad
 \tau_{\rm path}=[O,M]^{1/4}+[M,E]^{1/4}.
$$
The former measures the timelike chord. Only an inertial track has a physical time dilation given by its endpoint chord. Even the path sum needs an assumption about what happens between witnesses.

The **future ruler** receives only the distinct E,B and C,B counts and the number common to those two intervals. Let $u=\sqrt{[E,B]}$, $w=\sqrt{[C,B]}$ and h the common fraction. The positive squared spacelike interval s between C and E solves
$$
 l=\frac{2uw}{u+w+s+\sqrt{(u+w+s)^2-4uw}},\qquad
 h=l^2\left(1+\frac{2ls}{uw-l^2}\right).
$$
The common volume decreases with s. In the flat host $w=(1-c_0)^2$ where $c_0$ is C's fractional time. Subtracting the interval squares gives
$$
 c_0=1-\sqrt{w},\quad t=1-\frac{u+w+s}{2\sqrt w},\qquad
 r=\sqrt{s+(t-c_0)^2},\qquad \bar\beta=r/t .
$$
Thus r relies on overlap and a rest-frame projection, without any past clock reading. A reading of dilation $t/\tau$ combines both instruments. The two sets of records are correlated through a common random population. Interpreting the average speed as an outgoing asymptotic speed requires inertial motion and no additional acceleration beyond E. Absolute momentum still requires an independent mass or energy calibration.

**Simulation check.** All nine interval indicators are sampled jointly on each host. The forward model computes every subset intersection by discarding implied cone bounds, cutting at the switches between co-axial sphere surfaces, integrating the minimum transverse disk area analytically along the axis and using time quadrature. The probability of each exclusive incidence pattern follows by subset inversion. Multinomial sampling then supplies exactly the summaries of an iid host up to integration and rounding error. Patterns below $10^{-13}$ were discarded and the weights renormalized. Individual and overlap volumes were checked against the analytic laws to absolute $2\times10^{-8}$. Population inverses pass $10^{-6}$ relative. No full random order, curvature fit or physical experiment was required. Flat dimension four is supplied here, unlike the restricted-family test in [0356](../LAW-0356/curved.md).

## Failures before the extra echo

An empty interval, saturated overlap, missing spacelike root or nonphysical return is a failure for its affected reading. Each miss counts as unit relative error. For the future reader require $0<r<t<1$. This causal check can suppress an otherwise close numerical radius at high speed. Dilation additionally requires $t\ge\tau$. The table gives percentage RMS on the positive arm, and pass counts within 15% on **both** arms together. Each case has 128 hosts of 1,048,576 events.

|Positive and negative speeds|Clock chord|Radius|Speed|Dilation|Joint clock passes|Joint speed passes|
|---|---:|---:|---:|---:|---:|---:|
|.6, .6|.222%|.301%|.378%|.245%|128|128|
|.8, .4|.380%|.387%|.555%|.434%|128|128|
|.95, .95|1.429%|.441%|.731%|1.504%|128|128|
|.9983, .9983|83.90%|63.74%|63.74%|89.22%|0|47|
|.25 then .95 on each arm|.220%|.319%|.394%|.235%|128|128|

For the last row only endpoint quantities appear. The hand-imposed change in velocity requires an external impulse. It produces the same endpoints as .6 throughout. Their entire endpoint-record laws agree. Yet the path-to-chord duration ratio is .80031 for the accelerated case versus 1 for the inertial case. A threshold .90 correctly separates all 128 positive-arm trials in each case at this dose using the extra M. A missed intermediate acceleration remains viable. The unequal-speed trial can represent unequal masses with matched momentum, but the geometry does not itself enforce that balance.

For 128/128 the individual Wilson 95% limits are [.971,1]. For 47/128 they are [.289,.453]. At 0/128 the upper limit is .029. The exact single-case lower-tail cutoff of 107 successes has size .0161 at true success .90 and power .9927 at .75. The scores reuse hosts and carry no family-wide inference.

The failure near light speed has a discrete origin. The expected number in the direct chord is
$$
 N t^4(1-\beta^2)^2.
$$
At .9983 the expectation is .394798 and the single-arm chance of zero is .674. Even a count of one is too large to yield 15% accuracy, so no direct clock can pass this particular inversion at this dose. Exact binomial calculations at 16,777,216 and 67,108,864 events give single-arm success probabilities .847 and .994. These two calculations are exploratory.

## A paid repair on the very same fast hosts

After the failure, add a marked, radial null exchange U→E→V on the positive arm with send U and arrival V on the central rest line. Draw the supplementary interval categories **conditional on the original incidence totals**, preserving every original realization. The two marks carry exact light-cone information that is unavailable in an unmarked order. For an inertial straight track in flat space, write $u_e=t-r$, $v_e=t+r$. Count the complement of the large U,B interval and the O,V interval,
$$
 u_e=1-[U,B]^{1/4},\qquad v_e=[O,V]^{1/4},
 \quad \tau_{\rm echo}=\sqrt{u_e v_e},\quad r_{\rm echo}=(v_e-u_e)/2,
 \quad \frac{|\mathbf p|}{mc}=\frac{r_{\rm echo}}{\tau_{\rm echo}}.
$$
For fixed t with $2t<1$, the expected missing count from U,B is $N[1-(1-u_e)^4]\sim 4Nt(1-\beta)$. The direct chord is quadratic in $1-\beta$ at the same t. This linear improvement in rare-event probability needs extra records. The echoed duration is a geometric inference, not a second independently ticking moving clock.

At 1,048,576 the echo gives **.941%** chord RMS, **.0222%** radius RMS and **.950%** proper-speed RMS. All three individually pass in 128/128 trials. At 16,384, proper speed passes 125/128 with 6.83% RMS. A first-leg delay of .00025 host units, modeled as an earlier send with unchanged E and V, biases the inferred proper speed upward by **23.7%**. Deriving order geometry from a marked null link presupposes synchronization through a light channel, zero recognition latency and negligible signal recoil. The send mark must be physically prepared before the reflection, or found in an already existing reference record. A free untracked probe cannot do this without specifying the carrier source, information and momentum budget. No claim of autonomous prediction.

**What survives.** Conditional ratios come from order counts. The reference worldline, tag selection, density law, isolated straight segments and common causal cone are external. A global scale change accompanied by the inverse fourth-power density change leaves every input record intact. Any fundamental metric with the same statistics remains compatible.
