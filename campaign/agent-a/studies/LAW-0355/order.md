# What sets the resolution of a nearly null ruler?

[Design frozen before scoring](orderplan.md) · [Code](order.py) · [3,840 joint records](order.csv) · [All results](order.log)

**Finding.** The two ends of the diamond can contribute to one common distance fit even when one of them has no events in a narrow region. This improves near-null completeness without supplying simultaneous endpoints. The regular clock and ruler errors both scale as $n^{-1/2}$ at fixed interior geometry, but have different coefficients. Close enough to the null cone even the fixed-geometry error law is a poor finite-sample description.

## Records and inputs

This extends [LAW-0340](../LAW-0340/README.md) and [0341](../LAW-0341/README.md) on cone intersections, [0348](../LAW-0348/geometry.md) on age-free records, [0349](../LAW-0349/geometry.md) on unequal de Sitter intervals, [0350](../LAW-0350/geometry.md) on counting comparable pairs and [0354](../LAW-0354/order.md) on the two separate estimates. The causal-overlap method has [earlier precedent](https://arxiv.org/abs/2401.17376). The present test changes how the sparse counts enter the joint estimate.

Adopt the 0350 two curvature values at $24V/\pi=5.76$ and add a flat control. In original units $K=H^2/4$ is 0, .014589448742 or .153369014729. If y is the stereographic squared host parameter, solve $G_K(y)=5.76$ with
$$
G_K(x)=\frac{2[-\log(1-Kx)-Kx]}{K^2},\quad G_0(x)=x^2 .
$$
Rescale lengths by $\sqrt y$. In these units the host parameter is one and the dimensionless curvature is $z=Ky$, giving 0, .0346072 or .324378. The generator uses a flat conformal chart with metric $(dt^2-d\mathbf r^2)/[4(1-\sqrt z\,t)^2]$, host tips at times ±1, and a mark at the origin. For the reference pair use $(t,r_1)=\pm(0,.20)$, and for the hard pair $\pm(.19,.20)$. The chart placement and four-dimensional uniform physical volume law are supplied to the generator. The inverse sees **only count ratios, tag identities and the geometry family**, plus the chosen curvature calibration. The clock uses the origin-to-upper-tip interval. The ruler uses two marginals and their common count separately from each tip. Neither instrument uses the other one's readings.

For an optional curvature calibration, spend another n events in an independent, equally prepared host. Random disjoint matching gives n/2 independent Bernoulli records of comparability. Invert the probability P of [0350](../LAW-0350/geometry.md), clipped to the values at $z=0,.75$. Its population values .1, .101889 and .122199 agree with independent numerical quadrature. This assumes the same host preparation in both runs. The clipped estimate has a boundary bias in flat space. In the flat near-null row 62/128 calibrations hit zero even at the largest n. No measurement of an absolute density or dimensionful H follows.

## One distance parameter for both tips

Let $B=G_z(1)$, and $T(x)=\operatorname{atanh}\sqrt{zx}/\sqrt z$, with the continuous flat limit. A clock fraction m gives $T(G_z^{-1}(Bm))/T(1)$. The target is $-\log(1-\sqrt z)/(2\sqrt z\,T(1))$, equal to .5 only in the flat limit. For each end i of the host, let f,g,h be the two marginal fractions and the common fraction. Convert the marginals to $x=G_z^{-1}(Bf)$ and $y'=G_z^{-1}(Bg)$. At trial dimensionless squared chord q, define

$$
b=x+y'+q(1-zx)(1-zy'),\quad
l=\frac{2xy'}{b+\sqrt{b^2-4xy'}},\qquad
F_i(q)=G_z(l)+\frac{2l^2(x-l)(y'-l)}{(xy'-l^2)(1-zl)}.
$$

Each F decreases continuously from the smaller marginal volume. The same chord q applies at either end by de Sitter invariance. Solve $\sum_i F_i(q)=B\sum_i h_i$. Equivalently match the **sum of the two exclusive fractions** $\min(f_i,g_i)-h_i$. A measured zero on one side no longer forces a failed inversion. A saturated pair on both sides, an empty common region at either tip or a nonprincipal solution still fails. The distance ratio is $\arcsin\sqrt{zq}/(\sqrt z\,T(1))$. The flat version uses $\sqrt q$ and a numerical search ceiling of 1,000 for q.

**Independent checks.** At any conformal time the radial disk area at axial coordinate r is π times the positive part of the smallest $(t-t_j)^2-(r-r_j)^2$ over the relevant tips j. Split at pairwise sphere switches, integrate each quadratic exactly along the axis and use numerical quadrature in time with the conformal volume factor. All checked interval and intersection means match the analytic formula to relative $10^{-7}$. Population inversion and pair-probability calibration pass the same threshold. These are floating-point checks.

**Joint simulation.** The three marked events are mutually spacelike. The origin is halfway along the straight segment between pair endpoints, so a point to the future of both is to the future of the origin by convexity. The past and future unions are disjoint. This gives ten mutually exclusive cells, including the unmarked remainder. The incidence matrix W in [order.py](order.py) maps each cell to all seven order indicators. Joint multinomial draws sample exactly the conditional distribution of those records, up to floating-point probabilities. No large full order was built. The matching calibration is a binomial draw on the additional host. Each CSV row gives the inputs for all inverse variants. Branch 0 is flat, 1 low, 2 high. Pair 0 is reference and 1 near-null.

## Precision, power and failures

Relative RMS below includes a unit error for each missing trial. Each group has 128 independent preparations. Success means a returned reading within 15%.

|Near-null geometry|At n=65,536, separate tips missing → pooled missing|Separate RMS → pooled RMS|Pooled successes|At n=262,144, pooled RMS and successes|At n=1,048,576, calibrated RMS and successes|
|---|---:|---:|---:|---:|---:|
|Flat|17 → 1|37.52% → 14.45%|108|5.16%, 127|2.78%, 128|
|Low|23 → 0|43.15% → 11.29%|110|5.84%, 126|3.04%, 128|
|High|61 → 0|69.46% → 10.67%|112|5.02%, 128|2.55%, 128|

All columns before the last use supplied z. The last uses independent matched-pair calibration. The separate-tip control is evaluated on these same fresh records. The original LAW-0354 reported conditional RMS on surviving readings, so its RMS is not directly comparable. At 65,536 the pooled RMS passes 15% in this sample but the success fractions are all below .90. By 262,144 all three pass both thresholds. At the final size all 128 pass for each clock and ruler with supplied or calibrated curvature, giving Wilson 95% intervals [.971,1] per row. The single-case exact binomial lower-tail rejection cutoff is 107, with size .0161 at .90 and power .9927 at .75. These are synthetic performance diagnostics. No family-wide significance or empirical retirement is claimed.

At 65,536 on the near-null hosts, clock RMS is .395%, .316%, .198% in increasing z order, or .475%, .440%, .361% with the extra calibration. The earlier .342% was one flat sample. Ignoring the higher curvature entirely leaves 3.62% clock RMS at the largest size, against .048% with supplied z. The count clock and the spacelike measurement carry different failures.

## Why the constants cannot be shared

For category probabilities p and mean record vector $m=W^\top p$, a differentiable positive reading R has leading relative RMS $C_R/\sqrt n$ with
$$
C_R^2=(\nabla\log R)^\top[W^\top\mathrm{diag}(p)W-mm^\top]\nabla\log R.
$$
The two finite-difference steps $10^{-8}$ and $5\times10^{-9}$ give coefficients agreeing to relative $10^{-5}$. At fixed interior points missing probabilities vanish exponentially. Pooled F is smooth even when the true marginal volumes coincide because the minimum terms cancel. The table uses supplied z. Ratio intervals use 2,000 paired bootstrap samples from the largest size and preserve the common host.

|Geometry|Clock coefficient|Reference ruler|Near-null ruler|Observed near-null/clock RMS ratio, 95% range|Clock, near-null slopes over last three sizes|
|---|---:|---:|---:|---:|---:|
|Flat|.968|3.458|29.046|26.82 [22.75,31.53]|−.483, −.595|
|Low|.794|3.395|28.526|37.73 [31.38,44.98]|−.492, −.473|
|High|.517|2.996|25.240|53.03 [45.94,61.28]|−.511, −.517|

**Exploratory limit.** Hold unequal marginal parameters $x<y'$ fixed as $q\to0$. Expanding $x-l=q x(1-zx)(1-zy')/(y'-x)+O(q^2)$ in the intersection yields
$$
\frac{G_z(x)-F_i(q)}{B}
=\frac{x^2(1-zy')^2(3y'-x-2zxy')}{B(y'-x)^3}q^2+O(q^3).
$$
Since q scales as squared length, the rare exclusive mass e summed across tips scales as the **fourth power of length**. For fixed true smaller sides the chance of neither exclusive region receiving an event is $(1-e)^n$, about .00445, .00366 and .00081 at n=65,536. This is one failure mechanism, before all other cuts. In the sparse limit the useful dose is $ne$ and the leading relative RMS for the fourth-root inverse is approximately $1/(4\sqrt{ne})$ when $ne$ is large. For fixed unequal ages the onset of resolution therefore scales as $n^{-1/4}$ in length, despite the usual $n^{-1/2}$ precision at fixed positive length. This is a property of these summaries. It is not a lower bound for every instrument on an entire order.

A fundamental metric reproducing the same records remains allowed. Changing the flat-chart intensity by the conformal volume factor also preserves the order statistics. Removing supplied absolute units or simultaneity tags leaves the marked-event selection, density law, four-dimensional constant-curvature family and common host model as inputs.
