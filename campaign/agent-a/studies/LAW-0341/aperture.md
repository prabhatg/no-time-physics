# A four-dimensional aperture with two unavoidable sources of noise

[Protocol](aperture-plan.md) · [Simulator](aperture.cpp) · [Quadrature and analysis](aperture.py) · [Order scores](aperture.dat) · [Diagnostics](aperture.log)

I used [LAW-0340's point rule](../LAW-0340/four.md) and implemented a separate finite geometry and numerical test. The higher-order upper estimate below invokes the [parallel audit](chaos.md). The lower bounds and explicit first projection use the special geometry of this test.

**Result.** A smooth aperture reduces the measured SD by factors of 6.8–16.2 in the finite trials, but treating the sampled probes as independent underestimates the SD in every test. For the remote profiles below there are constants $0<c<C<∞$ independent of density and k such that, at all sufficiently small k with $ρ k^4≥1$,

$$
\begin{aligned}
\mathbb E S &\sim 437.80\,k^2,\\
c\left(\frac{k^4}{ρ}+\frac{1}{ρ^2 k^{10}}\right)
&≤\operatorname{Var} S≤
C\left(\frac{k^4}{ρ}+\frac{1+|\log k|}{ρ^2 k^{10}}\right).
\end{aligned}
$$

The mean coefficient is rounded and its integral is below. Thus at fixed geometry a power schedule $k=ρ^{-p}$ with $0<p≤1/4$ gives mean-square convergence to zero exactly for $p<1/5$. Compare the worst-case single-probe cutoff $p<1/10$ in the prior LAW. The profiles and instruments differ. The logarithmic gap remains for general schedules near the boundary. A variance lower bound alone does not exclude convergence in probability through rare tails.

## Instrument and sampling

Take the spatial three-torus of unit side and times [0,.5]. All causal pairs have unique flat lifts almost surely, since time separation is at most half the side. Every bent causal route between those endpoints lifts to that same displacement. The compact spatial quotient is a test apparatus. The source $f(t)=b(10t-1)$ and aperture $g(t)=f(.5-t)/\int f$ use $b(d)=e^{1-1/(1-d^2)}$ on $|d|<1$, zero elsewhere. Both are smooth and constant in space. Disjoint time supports imply zero local differential response. Set $L=.5$, $C_0=L^2β=1/\sqrt6$, $ε=1/(ρk^4)$. The score is

$$
S=\frac{L^2}{ρ}\sum_x g(x)Bf(x)
=\frac{C_0}{ρ^2 k^6}\sum_{y\prec x} g(x)f(y)c(N_{xy}).
$$

The layer list, binomial weight c, mean weight W and $α=π/24$ are as in the point rule. There is no local diagonal term here. Each order is one Poisson draw on the entire slab, with no conditioning on total count or detector count. Actual intervening ranks include all other receivers and emitters. The use of three k values on each draw is paired. A separate inserted point at time .4 and spatial origin reads the same order without altering the aperture. No data-dependent division by the realized aperture mass is used.

## First projection with all intervening-rank changes

Use t for receiver time, q for emitter time, $D=t-q$, $r=|\mathbf x-\mathbf y|$, $w=D^2-r^2$ and $s=αw^2/k^4$. All integrals below are causal. Define

$$
J(D)=4π\int_0^D r^2 W(s)dr,\quad
K(a,b)=4π\int_0^{a+b}r^2V_{a,b}(r) W'(s)dr,\quad D=a+b.
$$

Here $V_{a,b}$ is the volume of overlap of two three-balls of radii a,b separated by r. It is $4π\min(a,b)^3/3$ if one contains the other. Otherwise integrating circular sections of the two caps gives

$$
V_{a,b}(r)=\frac{π(D-r)^2}{12r}[r^2+2Dr-3(a-b)^2].
$$

The overlap is the measure of translations putting an inserted point between the endpoints. Spatial stationarity removes its position. By the Poisson insertion identity and $\mathbb E\Delta c=εW'$,

$$
\begin{aligned}
\mathbb E S&=C_0 k^{-6}\int f(q)g(t)J(t-q)dq\,dt,\\
h(z)&=ρ\mathbb E D_z S\\
&=C_0 k^{-6}\left[
 f(z)\int_{t>z}g(t)J(t-z)dt+g(z)\int_{q<z}f(q)J(z-q)dq
 +k^{-4}\int_{q<z<t} f(q)g(t)K(t-z,z-q)dq\,dt\right].
\end{aligned}
$$

Here z denotes insertion time, and $D_z$ adds a point. The first projection has exact variance $V_1=ρ^{-1}\int h^2 dz$ by the covariance identity in the parallel audit. The rank part can reinforce or cancel the endpoint terms. For k=.20 their separate $L^2$ norms are 43.98 and 39.00, while the total norm is 46.58.

### Sharp small-k behavior

The first three moments in w of $W(αw^2/k^4)$ vanish, by substituting s and integrating the polynomial against gamma weights. Its third moment is $-k^8/(2α^2)$. The moments here run from zero to infinity. Since $.1≤D≤.5$, extending a near-null expansion to infinity costs exponentially small tails. Expand $J=2π\int_0^{D^2}\sqrt{D^2-w}W(s)dw$ through cubic order. The mean divided by $k^2$ tends to

$$
\frac{C_0π}{16α^2}\int f(q)g(t)D^{-5}dq\,dt>0 .
$$

The endpoint parts of h are uniformly $O(k^2)$. For the rank part write $a=t-z,b=z-q$, integrate at fixed D over $0<a<D$ with the smooth weight $f(z+a-D)g(z+a)$. The radial factor after changing to w is $2πr V_{a,b}(r)$. With $δ=D-r$, its partial-overlap expression is

$$
\frac{π^2}{6}δ^2(12ab-4Dδ+δ^2).
$$

On the two contained-ball strips $0<a<δ/2$ and $0<b<δ/2$, replace this by the containment expression. After the a integration these corrections are smooth in w near zero uniformly in z and D. Indeed substituting $a=δx$ or $b=δx$ makes the limits fixed, and the integrated correction starts at degree four in δ. The combined expansion therefore starts at $w^2$. Integration by parts gives zero for the weight $W'(s)$ against powers $w^2,w^3,w^4$, and $k^{12}/α^3$ against $w^5$. The absolute sixth-order remainder integrates to $O(k^{14})$. Hence the rank term in h is uniformly $O(k^2)$.

For $.22≤z≤.28$ both a and b exceed .019 on the contributing support. Neither the endpoint terms nor the containment corrections enter the power expansion there. The coefficient of $w^5$ in the displayed radial expression is

$$
\frac{π^2}{6}\frac{7(3ab-D^2)}{32D^8}<0 .
$$

Thus $h/k^2$ has a strictly negative limit on that entire band and $V_1$ is bounded above and below by positive constants times $k^4/ρ$.

## Beyond the first projection

For the upper bound apply the [second-difference estimate](chaos.md) with a unit extent and rescale its overall bound by the fixed aperture and readout factors. Periodicity does not change the exponent. Lift pairs to the cover with the first point in the fundamental cube and the second in a neighboring cube. Overlap of two intervals on the quotient is the sum of overlap volumes with a bounded number of translated lifts. Cauchy–Schwarz bounds its square by that number times the sum of squared lifted overlaps. Each term admits the same angular and translation integrals, and shared endpoints can instead be lifted together. This gives $O((1+|\log k|)/(ρ^2k^{10}))$ for the variance after removing the linear projection.

**A second projection lower bound.** Restrict one inserted event y to the early source tail and another x to the late aperture tail. These are disjoint regions. A deterministic pair kernel H there integrated against the product of the two independent compensated counts has variance $ρ^2\int H^2$ and is orthogonal to every linear statistic. Its covariance with S equals $ρ^2\int H\,\mathbb E D_xD_y S$ by applying insertion twice. Taking H equal to that expected difference on any subset gives a lower bound $ρ^2\int H^2$ on the residual variance.

Choose a small fixed d, $d/2<t_y<d$ and $d/2<.5-t_x<d$, with $k^2/16<w<k^2/8$. The measure of such pairs is at least a fixed positive multiple of $k^2$ by radial integration. The direct contribution to $ρ^2k^6\mathbb E D_xD_y S/C_0$ is $g(x)f(y)W(s)$, with $W(s)>.9$. The remaining terms have three types.

* A new receiver x with y interior requires an older source $y'\prec y$. The correction is $k^{-4}g(x)\int_{y'\prec y} f(y')W'(s_{xy'})dy'$.
* A new source y with x interior gives the reflected correction with $x'\succ x$.
* Two interior insertions give $k^{-8}\int_{y'\prec y,x'\succ x}g(x')f(y')W''(s_{x'y'})dx'dy'$.

For the first term $f(y')≤f(y)$, and likewise $g(x')≤g(x)$ for the second. The derivative weights are bounded by fixed multiples of $e^{-s/2}$. For the double correction use $s_{x'y'}≥\max(s_{x'y},s_{xy'})$, so the exponential is bounded by the product of the two $e^{-s/4}$ envelopes. Each extension integral with its $k^{-4}$ factor is $O(d^2)$ uniformly. To see this, apply [the angular-cap inequality (1)](../LAW-0340/four.md) with $h(s)=e^{-s/4}$. The initial null extent $v_0$ and $v_0-u_0$ are bounded below, and the added coordinate time is at most d, so the upper integration limit in v is at most $v_0+2d$. Integrating $v-v_0$ gives the claim. All inequalities hold on the unique lifts of these ordered intervals.

Choose d sufficiently small to leave at least half the direct term. The profile product is then bounded below by a positive, possibly very small, constant on these fixed time bands. Squaring and integrating yields the residual lower bound $c/(ρ^2 k^{10})$. This is an asymptotic obstruction, with no claim of a useful finite lower coefficient.

## Full shared-order tests

Each SD uses 384 Poisson slabs. Parentheses on the aperture SD give one estimated standard error over 24 batches. The independent-probe column takes the square root of the mean sum of squared receiver contributions, dropping off-diagonal covariance. The mean-rank rival substitutes W(s) on each actual endpoint pair. The last column uses the exact first-projection integral evaluated numerically.

|ρ|k|Mean theory|Mean measured|Aperture SD|Point SD|Independent SD|Mean-rank SD|First SD|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1800|.16|−15.219|−15.543|22.76 (1.05)|291.0|18.80|3.35|1.951|
|1800|.20|5.016|4.729|2.734 (.103)|34.70|2.217|1.136|1.098|
|1800|.25|8.789|8.770|.980 (.036)|6.71|.704|.869|.819|
|3600|.16|−15.219|−14.986|5.788 (.259)|93.86|4.326|1.841|1.379|
|3600|.20|5.016|4.932|1.430 (.055)|20.86|.975|.761|.776|
|3600|.25|8.789|8.744|.601 (.020)|4.44|.444|.568|.579|

All six miss the absolute .05 remote target on bias alone. Empirical aperture SD exceeds the independent estimate by 21–47%. The two halves of aperture time have sample correlations .090–.238, with batch errors .047–.065, so some individual correlations are unresolved. The first projection gives .7% to 93% of measured variance. For ρ=3600, k=.25, the paired SD excess over the mean-rank rival is .034 ± .020, also unresolved. For ρ=1800, k=.20, the empirical mean is 2.7 batch errors below theory. No fit or rejection of that sample was made. The 5th to 95th percentile interval ranges from [−52.30,22.08] at 1800,.16 to [7.78,9.74] at 3600,.25. The realized mass $ρ^{-1}\sum g$ has SD .062 and .045 at the two densities.

The quadrature uses the two lens branches separately. Increasing time nodes from 24 to 36 and radial nodes from 32 to 48 changed the simulated-parameter predictions by under $1.3×10^{-6}$ relatively. At k=.035 the initial comparison missed by up to 1.51%. A further refinement changed the total projection by .025%. Even at .035 the mean divided by $k^2$ is about 564 versus 438 asymptotically. The small-k theorem is not a short-range fit.

Run `python -B aperture.py > aperture.log` using NumPy, SciPy and g++ on x86 with POPCNT. The script builds a temporary C++17 simulator and regenerates aperture.dat. Bitset interval counts are checked against explicit scans on selected rows of the first realization at each density. Random distribution implementations can differ between C++ libraries.

This instrument uses a prescribed frame, periodic lengths, source and detector durations, flat causal cone, density and k. Order counts supply the random ranks. The test derives neither durations nor distances. A fundamental metric producing identical records remains possible. The result concerns a weak field-equation pairing. It supplies no stable inverse, detector threshold or new gravitational dynamics.
