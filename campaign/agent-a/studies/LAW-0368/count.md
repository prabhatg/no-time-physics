# A time count and a spatial overlap on one bulk order

[Plan](countplan.md) · [Evaluator](count.py) · [Outcomes](count.log)

I received the static scalar metric and [0367's clock challenge](../LAW-0367/gravcheck.md) before the main scores. I adapted the idea of [Boguñá and Krioukov](https://doi.org/10.1103/PhysRevD.110.024008), who use a common past event and the overlap of causal intervals. Here two **parallel** diamonds have four tagged tips. The spatial instrument uses shared bulk events. No radar pulse, chain identification or return dwell enters it. The experiment supplies stationary supports, a common time window, and a way to recognize each event across both lists. Those tags restore structure absent from the [anonymous stream test](../LAW-0367/bulk.md). No autonomous initiation or solution to that earlier failure is claimed.

## Local calculation and finite-density test

In the local constant-potential limit of the proposed metric set the coordinate time span to T=2 and separation d=.8. The generator gives proper duration $\tau=T e^{-\phi}$, length $D=d e^\phi$ and $x=D/\tau$. Two simultaneous equal balls of radius s intersect in two spherical caps. In the proper frame, integrating these over both halves of the diamonds gives

$$
 V=\pi\tau^4/24,\qquad
 I=2\int_{D/2}^{\tau/2}\frac{\pi}{12}(4s+D)(2s-D)^2\,ds
 =Vf(x),\quad f(x)=(1-x)^3(1+x).
$$

This holds for $0\le x\le1$. Beyond that interval the common count vanishes and the ruler saturates. The detector sees the counts in the two intervals and their intersection. Let S be the average of the two counts and J their intersection count. The bulk law is independent Poisson counts in the common and two exclusive regions with means $\rho I,\rho(V-I),\rho(V-I)$. These are sufficient for the tested records. Directly generating these counts integrates out the hidden events. The simulated reader has no access to coordinates. The marked endpoints are excluded.

* The duration in zero-field reference units is $(S/N)^{1/4}$, where $N=\rho\pi T^4/24$ is the **known mean**, with perfect calibration. This estimates from pooled counts and avoids identifying the mean of a fourth root with the fourth root of a mean.
* Solve $f(\hat x)=J/S$ and multiply by the duration estimate for an independent spatial reading in the same units. The result targets $D/T$. The two errors are correlated.
* Conditional on a positive union count $U=2S-J$, the intersection count is binomial with size U and probability $f(x)/(2-f(x))$. Test fixed cones with arbitrary homogeneous recording intensity by the exact lower tail at $x=d/T$. This ratio test needs no density calibration. A zero union would fail all scores.

The generator uses $\phi=.05$ as an ideal uniform patch stress test. The table reports counts passing a 1% relative-error tolerance, or rejecting a null at level .01, per 4096 synthetic preparations. No empty unions occurred. [Individual 99% exact binomial intervals](count.log) cover simulation uncertainty only.

|N|φ|Density factor|Time|Length|Ratio x|Reject aligned fixed cone|
|---:|---:|---:|---:|---:|---:|---:|
|32|0|1|865|205|212|19|
|32|.05|1|801|266|229|91|
|4096|0|1|4093|2445|2332|34|
|4096|.05|1|4084|2289|2211|4096|
|65536|0|1|4096|4091|4087|43|
|65536|.05|1|4096|4090|4087|4096|
|65536|.05|.8|0|0|4062|4096|

The high-dose forecasts hold. At intermediate dose, time alone already exceeds 90%, and length misses it. A 20% density decrease gives a common limiting scale error of $0.8^{1/4}-1$ or about −5.43%. A constant unknown conformal factor multiplying all proper intervals by b and dividing density by $b^4$ leaves the complete causal order and counts invariant. Even this bulk comparison can therefore establish only a relative ratio without a standard.

## An adversary and an extra test

A fixed-cone laboratory can use duration T and uniform intensity $\rho e^{-4\phi}$ to match each individual count distribution. An unreported shift δ of the second center makes the intersection volume in flat coordinates

$$
 I_\delta=\int [T-r_A-r_B-\max(|r_A-r_B|,|\delta|)]_+\,d^3y,
$$

where the radii are distances to the static centers. The integrand is the overlap of the two allowed time windows. The evaluator integrates it in prolate coordinates $u=(r_A+r_B)/d$ and $v=(r_A-r_B)/d$. At δ=.2416059912 the overlap fraction agrees to displayed precision with .2504544806 at φ=.05. Existence of an exact match follows by continuity between δ=0 and d. As $\delta<d$ and $T-\delta>d$, all four tip relations also agree. The full law of the three counts is identical, even with unlimited repeated sampling. This rival pays one additional alignment parameter. It fails if alignment is independently controlled.

**Exploratory after scoring.** Record two more interval counts from each early tip to the opposite late tip. In the uniform laboratory with relative proper offset $u=\delta/T$ and $1-|u|>x$, their mean ratios to the single count mean are $a,b=[(1\pm u)^2-x^2]^2$. Hence

$$
 u=(\sqrt a-\sqrt b)/4,\qquad x^2=1+u^2-(\sqrt a+\sqrt b)/2.
$$

The aligned model predicts .64734 for both. The lag rival predicts 1.20165 and .37575. These crossed intervals require access to additional bulk events and have no finite-dose power forecast here. An adversary free to move the physical supports to reproduce x or to change density separately in each region has additional freedom. A fundamental metric generating the same records remains admissible.

## Exterior test of finite aperture

The local approximation requires independent validation in the actual exterior field. Keep the four tips fixed at the ends of the same coordinate windows, radii $r_e=R-ed/2$ with $e=\pm1$. Write $U=1/r$, with source strength μ and $\phi=\mu U$. The derivative of the volume element is $2U$. A ray crossing distance s acquires coordinate delay $2\mu\int_0^s U\,dl$ to first order by stationarity of its unperturbed path. Each half of the flat intersection is a cap in the sphere of the farther center. Measure direction cosine z toward the other center. Then $U_e(l,z)=(r_e^2+2er_elz+l^2)^{-1/2}$. At fixed position the available time interval has width $2(1-s)$ where s is distance to the farther center. Its derivative is minus twice the single-leg delay derivative. The moving seam has equal integrands on both sides. Thus

$$
 I'=8\pi\sum_e \int_{d/2}^1 s^2 ds
 \int_{d/(2s)}^1 dz\left[(1-s)U_e(s,z)-\int_0^s U_e(l,z)\,dl\right].
$$

The other evaluation integrates the volume density on time slices of the two caps and adds the first variation of their curved boundaries. The shell calculation integrates the ray exactly and the slice calculation integrates its angular average exactly. Both Gauss orders and methods agree within $10^{-9}$, a numerical check sharing the same ray assumption. For S now denoting the mean of the single volumes, [the static result](../LAW-0367/gravcheck.md) gives $h=S'/(4V_0)=-(1/r_++1/r_-)/2$ with $V_0=\pi T^4/24$. Use the original flat rule on mean volumes. Its dimensional derivative is

$$
 \hat D'=dh+T\frac{I'/V_0-4hf(d/T)}{f'(d/T)},\qquad
 D'=\int_{R-d/2}^{R+d/2}\frac{dr}{r}.
$$

|R|Estimated slope|Proper radial slope|Recovered fraction|
|---:|---:|---:|---:|
|2|.349439|.405465|.86182|
|3|.251932|.268264|.93912|
|6|.131509|.133531|.98485|
|24|.033305|.033336|.99905|

The sign transfers everywhere. The 1% derivative test fails except at 24. This is a geometric bias even with unlimited sampling. It limits the spatial inference and leaves the static metric itself untested by this synthetic comparison. All rates, timing alignment, spatial supports, propagation law and metric remain generator inputs.
