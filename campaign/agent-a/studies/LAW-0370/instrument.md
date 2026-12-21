# Can counts forecast an echo before its launch?

[Design frozen before scoring](instrumentplan.md) · [Evaluator](instrument.py) · [Full results](instrument.log)

I received the proposed exterior metric and the previous [parallel overlap](../LAW-0368/count.md) and [late-window objection](../LAW-0369/restored.md), without the present gravity scores. This independent challenge concerns the readout. No force result was used. Assume stationary tagged endpoints at R and 2R, an outward baseline d=.7 at each, common coordinate spans of one and ideal Poisson sampling. Set R=10⁸ in span units. Write the exact synthetic metric as

$$ds^2=-a^2 dt^2+b^2 d\mathbf x^2,\qquad a^2=1-x,\quad b^2=1+\gamma x,\quad x=2\mu/r.$$

The near value x=.002 is hidden. Coordinate placement, relative radial scale, synchronization and metric family are supplied. The exact continuation beyond linear order is a test assumption. It is not a consequence of a first-order action.

## What can reach the recorder?

Count one time interval at each inner tip pair, then an interval from the outer early tip to the inner late tip. The windows do not overlap. Each count is available locally at the late tip by assumption. The last observation closes at −2R. Along the radial route from 2R to R the light travel time is at most 1.003R for every specified case, including the extra quadratic term. Two 64-bit words take one coordinate unit to transmit. Even allowing 1.1R for collection and transmission and 16 units for computation, the forecast can be stored before −R/2. The near launch is at zero. The forecast sees no echo records or launch-time samples. This assumes error-free data carriage, immediate aggregation of huge local counts and a stable field throughout. No physical detector capable of that throughput is derived.

In a constant patch the diamond volume is π/24 times the fourth power of proper timelike separation. Let A,C,F,H be square roots of observed counts divided by N **inside** each root, for the two near and then two far windows. Use the same symbols for their noiseless limits. For near count gain G,

$$A=\sqrt G(1-x),\qquad B=(A-C)/d^2=\sqrt G(1+\gamma x).$$

The far station has x/2. A gain multiplies the Poisson intensity throughout a station. The time estimate is $\sqrt{1-\hat x}$ and the spatial estimate $d\sqrt{1+\hat\gamma\hat x}$. Forecast twice the latter for the prompt round trip. The evaluator instead computes the true length $\int_R^{R+d}b\,dr$ and proper echo $2a(R)\int_R^{R+d}b/a\,dr$, sampling separate Poisson ticks on the latter. Agreement of the range and radar tests shares the same optical law.

* Mode 0 fixes G=1. A single station cannot determine its gain from those two counts. At fixed A,B every admissible $s=\sqrt G$ gives $x=1-A/s$ and $\gamma=(B-s)/(s-A)$. Even infinite sampling has this ambiguity.
* Mode 1 uses F and sets $s=2F-A$. The two-station prediction can absorb common thinning or brightening, at the cost of assuming a shared gain and inverse-radius field.
* Mode 2 uses $p=B/A-1$ and $q=(F-H)/(Fd^2)-1$. Then $x=(p-2q)/(p-q)$ and $1+\gamma=pq/(p-2q)$. This eliminates independent gains. But $p-2q$ starts at order $x^2$. A first-order theory does not supply the information that made this cancellation useful.

## Scoring

The table gives counts per 4096 synthetic draws at γ=1 from the corrected generator. Require relative error below 10 parts per million independently on time, length and echo, and absolute γ error below .01. Joint requires all four. Invalid roots and nonphysical x fail. All trials, median γ and individual exact 99% binomial intervals for γ success and joint success appear after **Stable generator replay** in the log.

|N|Gain or change|Mode|Time|Length|Echo|γ|Joint|
|---:|---|---:|---:|---:|---:|---:|---:|
|10¹²|Common +40 ppm|0|2137|2083|2032|0|0|
|10¹²|Common +40 ppm|1|4096|4096|4096|4096|4096|
|10¹²|Far +20 ppm only|1|2060|2052|2077|0|0|
|10¹²|Nominal|2|61|59|61|30|30|
|10¹⁸|Far +20 ppm only|2|4096|4096|4096|4096|4096|
|10¹⁸|Add x² to spatial factor squared|2|0|0|0|0|0|

Mode 1 at 10¹² achieved 4096/4096 for all three γ settings with nominal or common gain, individual 99% interval [.99871,1]. A 20 ppm far gain error yielded 0/4096 in each setting, interval [0,.00129]. Mode 2 passed 4096/4096 at 10¹⁸ under all stationary gain tests with the exact nominal metric. Adding $x^2$ to $b^2$ produced a median γ of .33533 instead of one. In fact with $b^2=1+\gamma x+c x^2$, the inferred $1+\gamma$ tends to $(1+\gamma)^2/(1+\gamma+c)$ as x tends to zero at unlimited dose. Removing the gain prior therefore replaces it with a higher-order field assumption.

## Numerical and physical limits

The score uses the constant-patch Poisson means. For the varying metric, all sampled diamonds are confined within two coordinate units of each station because the coordinate speed is below one. Bound the volume element $ab^3$ and speed $v=a/b$ separately by extrema on this interval. For each fixed bounding speed the coordinate volume relative to the flat central interval is $v^3(1-d^2/v^2)^2$, taking d=0 for central counts. This encloses each true mean within about $3.6\times10^{-10}$ fractionally. Evaluating corners gives maximal decoded changes at the means of about $1.08\times10^{-7}$ on time, $7.54\times10^{-8}$ on length and .000218 on γ. The decoded squared scales and γ are monotone separately on these small boxes, as follows from the formulas with positive denominators. These floating checks do not make the Monte Carlo intervals cover arbitrary metric or device systematics.

**Numerical failure retained.** One million NumPy Poisson draws at mean 10¹⁸ gave standard deviation 1.232 times the target and a 3.11% three-sigma tail. The first run is superseded. The second uses the same cases and seed with a separate rejection sampler. At mean λ let $m=\lfloor\lambda\rfloor$. The difference h of two independent geometric samples has mass proportional to $\exp(-|h|/\sqrt\lambda)$. Accept with log probability $\log[P(m+h)/P(m)]+|h|/\sqrt\lambda-1$ for Poisson P. The envelope follows from bounding the log ratio for positive h by $-h(h-1)/(2(\lambda+h))$ and for negative h by $-|h|(|h|-1)/(2\lambda)$. Up to $2\sqrt\lambda$ these quadratics plus the linear proposal correction stay below one for λ≥10⁷. Beyond that the exact ratios decrease even with the correction. The implementation evaluates a centered Stirling difference with a degree-16 log series, asserting that all sampled arguments remain small. This is floating point rejection sampling. The repeated diagnostic gives SD ratio .999553 and three-sigma rate .2710% at 10¹⁸. Both runs preserve the qualitative decision.

This tests a prior record transfer under controlled conditions. Counts supply relative time and length through assumed volume, placement and signal laws. Absolute standards, a responsive dynamical order and the necessity of emergent spacetime remain unresolved. A fundamental metric with exactly these records is allowed.
