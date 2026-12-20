# One host for dimension, curvature, clock and ruler

[Design](curveplan.md) · [Code](curved.py) · [Results](curved.log) · [LAW-0355 definitions](../LAW-0355/order.md)

**All three geometries pass by 262,144 total events with a same-host calibration.** This removes the additional equally prepared host in the earlier count experiment. It is a separate test from the [clamped cell](records.md), with different marks and a constant-curvature family. The code adapts the earlier cone generator and pooled inverse. The dimension screen, allocation and trials are new.

## Selecting a geometry

Randomly split one conditional iid host of N events. Use one quarter in N/8 disjoint pairs. Count how often a pair bounds an interval, including an empty one. This samples total interval abundance, summed across all interval sizes. No interval size histogram or external geometric label enters the fit. The other three quarters supply a common set of cone-membership records for both instruments. Conditional on the geometry and N, independent pair-binomial and joint membership-multinomial draws exactly represent the split statistics up to numerical probabilities. No second host or full order simulation is used.

For a diamond with conformal-chart tips ±1, set $h=\sqrt z$, $R=1-|t|$, $r=uR$ and $0\le u\le1$. The conformal factor is $1/[2(1-ht)]$. A spatial radial shell is weighted by $(d-1)u^{d-2}du$. Up to the same dimension-dependent factor, the host volume is
$$
I_d(z)=\int_{-1}^{1}R^{d-1}(1-ht)^{-d}dt
=2\sum_{k\ge0}\frac{z^k}{d+2k}.
$$
Expand in ht and integrate the even powers by the beta integral. For a uniformly chosen point at t,r the upper subdiamond has chord $v=[(1-t)^2-r^2]/[4(1-ht)(1-h)]$ and normalized squared interval parameter $x=v/(1+zv)$. By de Sitter symmetry its volume has the same form at scale $\sqrt x$. Averaging the upper-subdiamond volume fraction over the first point, and doubling for the two possible directions, gives
$$
P_d(z)=\frac{2}{I_d(z)^2}\int_{-1}^{1}\int_0^1
\frac{R^{d-1}(d-1)u^{d-2}}{(1-ht)^d}
x^{d/2} I_d(zx)\,du\,dt .
$$

Compute 41 equally spaced samples on $0\le z\le.4$ for each dimension. Choose the closest band under piecewise linear interpolation in z. The fractions increase on the grid. The d=3,4,5 bands are [.22857,.26457], [.10000,.12941], [.04262,.06244]. Check quadrature at orders 32 and 56, the flat gamma-function values and the earlier d=4 series, all within $2\times10^{-6}$. No rigorous continuous-band enclosure is claimed. When four dimensions win, invert the earlier series with clipping at z=0 and .4. A different selection counts as a missing reading in the four-dimensional tests. The range inverse is implemented only for d=4. The screen knows the candidate family and curvature bound. A single fraction need not separate dimensions under a wider family or an unknown density profile.

## Cost and precision

Each condition has 128 independent draws. All 3,072 four-dimensional selections were correct. All 1,536 dimension-three and dimension-five control draws were identified correctly at the two tested doses and three control curvatures. The latter use the same quadrature prediction to generate the binomial fraction and test the decision rule. They give no independent evidence of that geometry. At 128/128 the individual Wilson 95% interval is [.971,1]. At the largest dose the flat near-null branch clipped to zero in 58/128 runs. Curvature error at a boundary remains asymmetric.

|True z|At N=1,048,576 near-null z RMS error|Clock relative RMS on near-null trials|Near-null ruler RMS|Reference ruler RMS|Near-null passes at N=65,536 then 262,144 then 1,048,576|
|---|---:|---:|---:|---:|---|
|0|.01092|.178%|3.382%|.387%|88, 124, 128|
|.0346072|.01456|.197%|2.897%|.378%|89, 125, 128|
|.324378|.01013|.152%|3.239%|.355%|109, 126, 128|

A pass requires an actual reading within 15%. Missing readings carry unit relative error. At 16,384 near-null misses were 55, 52 and 30. At 65,536 the flat near-null branch still missed once. At 262,144 near-null RMS fell to 6.59%, 5.89% and 5.69% with no misses. With known high curvature the largest near-null host gives .058% clock RMS, versus 3.618% if taken flat. The one-case lower-tail binomial rejection threshold 107 at .90 has size .0161 and power .9927 at .75. No family-wide inference. The clock uses an interval fraction, and the ruler uses two overlap systems without that clock reading or a simultaneous-pair tag. Both require the fitted geometry and supply ratios only. A fundamental metric with the same records remains allowed.

## Why the onset is a fourth root

In the [previous overlap notation](../LAW-0355/order.md) fix unequal marginal parameters $0<x<y$, let $B=G_z(1)$, and send the positive squared chord q to zero. Write $\delta=x-l$. The small-root quadratic gives the exact relation
$$
\delta(y-x+\delta)=q(1-zx)(1-zy)(x-\delta).
$$
Consequently $\delta=q x(1-zx)(1-zy)/(y-x)+O(q^2)$. Let F be the common volume. As $G'_z(l)=2l/(1-zl)$, the rational term in F equals $G'_z(l)\delta\, l(y-l)/(xy-l^2)$. Taylor expansion cancels its entire first-order contribution:
$$
G_z(x)-F=\delta^2\left[\frac{yG'_z(l)}{xy-l^2}+\frac{1}{(1-zl)^2}\right]+O(\delta^3).
$$
Substitution yields
$$
\frac{G_z(x)-F}{B}=
\frac{x^2(1-zy)^2(3y-x-2zxy)}{B(y-x)^3}q^2+O(q^3).
$$
The code checks this coefficient at $q=10^{-5}$ to .2%. For relative separation L, $q=T(1,z)^2 L^2+O(L^4)$. The two disjoint rare regions therefore have total probability $e=A L^4+O(L^6)$ with A positive. With $m=3N/4$ independent range points and $L=cN^{-1/4}$, the chance of at least one rare event approaches $1-\exp(-3Ac^4/4)$. For a smaller asymptotic order it tends to zero. This proves the onset exponent for these summaries at fixed unequal marginals. A first hit is necessary in the unsaturated limit, and gives no guarantee of precision. It does not bound other instruments. For a fixed nonzero interior separation the usual error scaling can still be $N^{-1/2}$.
