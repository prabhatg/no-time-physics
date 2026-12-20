# A local curvature term survives even when the total action loses the shape

[Protocol](geometry-plan.md) · [Code](geometry.py) · [Results](geometry.log) · [Draws](geometry.dat)

The running operator has a specific nonminimal curvature response. At a fixed interior probe in two dimensions, with $h=e^{2σ}$ and $κ=σ_{uv}$,

$$
h(r+m^2)Dφ\longrightarrow φ_{uv}+(m^2 h+κ)φ
$$

in mean square for smooth test fields on the stated Poisson background. With $ds^2=h\,du\,dv$, $\Box=4h^{-1}\partial_u\partial_v$ and curvature convention $R=-4h^{-1}\partial_u\partial_v\log h$, this is $(\Box-R/2)/4+m^2$. The choice of m follows the [common calibration](plan.md). The curvature term shares the sign and normalization of the causal set d'Alembertian in these conventions. The analytic result concerns operator action. Convergence of a curved retarded inverse is a separate question, and the sampled inverses fail the numerical target.

## Derivation at a single event

Take Poisson intensity $ρh$ on the unit square, with h smooth and bounded above and away from zero. Let $x,y$ be distances into the causal past of a fixed probe at $(u,v)$. Write $a(x,y)=h(u-x,v-y)$, $p(x,y)=φ(u-x,v-y)$, $V(x,y)=\int_0^x\int_0^y a(s,t)\,dt\,ds$. Conditioning on an event at the probe leaves the rest Poisson. The mean of the weighted past sum is exactly

$$
T_r=r\int_0^u\int_0^v e^{-rV} P(rV)\,a p\,dy\,dx,\qquad P(z)=1-2z+z^2/2 .
$$

This follows from the Poisson generating function on each interval. The expected calibrated operator is $(r+m^2)φ-2r T_r$. Keep $r=ρε$ as elsewhere and do not refit the normalizations across profiles.

Use $z=V/x$ with its continuous limit at x=0. The Jacobian is $\partial_y z=\bar a(x,y)=\int_0^1 a(sx,y)\,ds$. In the new coordinates let $b(x,z)=p(x,y)a(x,y)/\bar a(x,y)$. Then $b(0,0)=φ(u,v)$ and

$$
b_{xz}(0,0)=\frac{p_{xy}}{a}+\frac{p}{2a}\partial_x\partial_y\log a
=\frac{φ_{uv}+κ φ}{h}.
$$

For example $y_z=1/a$ and $y_{xz}=-a_x/(2a^2)$ at the origin. The term multiplying $p_y$ from the coordinate change cancels the derivative of $a/\bar a$. This cancellation removes an unphysical first derivative.

To control the past edges, put $X=x/u$, $Z=z/v$, $\lambda=r u v$, $B(X)=V(uX,v)/(uXv)$, and $b_*(X,Z)=b(uX,vZ)$. The new domain has $0<X<1$, $0<Z<B(X)$. The product $XB(X)$ has strictly positive derivative bounded below by the minimum density. Integrating at fixed $s=XZ$ gives the trace

$$
J(s)=\int_{x_s}^1 b_*(X,s/X)\,dX/X,\qquad x_s B(x_s)=s .
$$

Near zero, $x_s/s$ is smooth positive. Subtract the value at zero and the two single-axis increments from $b_*$. The remainder is XZ times its rectangularly averaged mixed derivative. Split that derivative into its value at zero, its two single-axis increments and an $O(XZ)$ remainder. Each axis-only integral is a smooth constant plus a linear term up to $O(s^2)$, using the variable Z instead of X for the second axis. The mixed remainder is $O(s^2(1+|\log s|))$ after integration. The argument may use a smooth extension to a bounding rectangle, with constants controlled by the lower density and bounded derivatives. Therefore

$$
J(s)=[b(0,0)+s u v b_{xz}(0,0)]\log(1/s)+c_0+c_1s+O(s^2(1+|\log s|)).
$$

In $T_r=\lambda\int e^{-\lambda s}P(\lambda s) J(s)ds$, the two polynomial terms vanish up to exponential tails since $\int_0^\infty e^{-z}P(z) z^q dz=\Gamma(1+q)q(q-1)/2$. Differentiating at q=0,1 gives the two logarithmic terms. Thus

$$
T_r=φ/2-b_{xz}(0,0)/(2r)+O((1+\log\lambda)/\lambda^2),\quad \lambda\ge1 .
$$

This proves the fixed-probe mean result and makes explicit why the past corner needs separate treatment.

The [earlier add-one variance bound](../LAW-0339/remote.md) extends to this density. Each integration against the intensity gains at most a factor $\sup h$, and each exponential tail for an interval uses $V\ge(\inf h)xy$. The same rectangle overlap bound and the same finite difference bound on the count weights still apply. Thus the variance of the calibrated row is $O(r^2 ε(1+\log r)^2)$ uniformly in the probe for a bounded external field. It vanishes for the proposed running sequence. This controls one marked probe, without a maximum over all events.

## Boundary term in the gravity action

This extension followed the numerical tests. For m²=0 let $L_i=r(D1)_i$ and $A=4ε(n-2\sum w)=4\sum_i L_i/ρ$. For a flat density the mean row at a probe is $r e^{-\lambda}(1-\lambda)$, by the same rectangle integral. It integrates over the square to $1-e^{-r}$. The pointwise limit of zero alone would lose this entire contribution.

Consider either curved profile at either sign of t. The density is exactly one along all four boundaries. In the scaled past rectangle $h(u(1-X),v(1-Y))-1$ and its derivatives of every fixed order are uniformly $O(uv)$, by factoring the two past-boundary zeros. For the constant probe field this gives $B-1=O(uv)$ and $b_*-1=O(uv)$ also in smooth norms. The inverse coordinate map has bounded derivatives by the positive density floor. In the trace expansion the difference from flat consequently has a remainder bounded by $Cuv\,s^2(1+|\log s|)$ near zero. The upper endpoint shift is also $O(uv)$, contributing at most an exponentially small term times uv away from zero. Equivalently $x_s/s$ and its fixed-order derivatives differ from the flat values by $O(uv)$ on the common small-s interval.

For $\lambda\ge1$ this makes the mean row difference $κ/h+O((1+\log\lambda)/\lambda)$. For $\lambda<1$ the original integral gives a uniform difference $O(r\lambda uv)=O(\lambda^2)$ by smoothness of the kernel on a bounded interval. Even multiplying the flat row by $h-1$ only adds $O(\lambda e^{-\lambda}(1+\lambda))$. Dominated convergence now gives

$$
\mathbb E A\ \to\ 4+4\int_0^1\int_0^1 κ\,du\,dv=4
$$

since the integral is a difference of four corner values of σ. For the separable density the rank law is exactly flat by independent coordinate changes.

In fact A tends to 4 in mean absolute error for these unweighted Poisson ensembles. Replace each row by its deterministic conditional mean at the same position. The expected absolute error in the normalized sum is bounded by four times the uniform row standard deviation by the one-point Poisson summation formula and the triangle inequality. This requires no independence between rows. For the remaining deterministic-function Poisson sum the variance is $16\int h(\mathbb E L)^2/ρ=O(r^2/ρ)$ by the flat bound plus the bounded difference. Both errors vanish. Consequently $e^{iA}$ also tends to one common phase $e^{4i}$. This argument neither bounds a growing matter determinant nor passes automatically to a measure tilted by it.

## Finite tests

The three interior probes and two fields in the [design](geometry-plan.md) use the same flat calibration. Numerically integrate the exact Poisson mean by tensor Gauss quadrature on dyadic subdivisions. The 16 to 32 point changes stay below 1.2 × 10⁻¹⁰. These are floating convergence estimates. The table reports maxima of absolute residual divided by one plus the magnitude of the respective target, across all probes, fields, masses, deformations and controls.

|r|Predicted +κ|Minimal|Opposite −κ|
|---:|---:|---:|---:|
|256|1.3592|12.2636|3.5392|
|4096|.25634|7.19124|2.84799|
|16384|.10047|6.88304|2.91181|
|65536|.03502|6.68743|2.93317|

The 5% gate passes only at the last listed r, corresponding to ρ=2⁶⁴. This is a mean calculation, far above the simulated densities. At (.81,.43) with profile A+ and a constant massless probe, the calculated hL is 6.68743 versus κ=6.56943. At the same point the separable control gives approximately zero although h=.84360.

### A source held fixed under inversion

For mass parameter m²=0 or 1, use $s_j=[1+(m^2h+jκ)uv]/h$, j=1,0,−1. This is a manufactured source with zero characteristic data for the target $φ=uv$. In the continuum integrate $φ=\int_0^u\int_0^v[h s_j-(m^2h+κ)φ]$. Tensor Gauss collocation using integrated Legendre polynomials at 16 and 32 nodes per axis changes the relative errors by less than 10⁻⁶. The j=1 source reproduces uv to roundoff, as expected by construction. For the curved cases the minimal source misses by .1211–.1691 in relative coordinate L². The opposite source doubles that error by linearity. This checks sensitivity of the chosen observable.

For the actual sampled operator, apply $G s_j/(r+m^2)$ on each fixed-count order. This includes the contact term. At n=1024, r≈5.657, m²=1, the relative errors on event coordinates are as follows. Intervals are nominal 95% Student half-widths over twelve independent draws paired across profiles.

|Profile|Predicted +κ|Minimal|Opposite −κ|
|---|---:|---:|---:|
|Flat|.590 ± .017|.590 ± .017|.590 ± .017|
|A+|1.283 ± .062|.593 ± .016|1.235 ± .077|
|A−|1.597 ± .071|.614 ± .018|1.617 ± .085|
|B+|1.032 ± .012|.589 ± .015|1.119 ± .033|
|B−|1.026 ± .017|.595 ± .021|1.121 ± .023|
|Separable|.572 ± .027|.572 ± .027|.572 ± .027|

**The minimal source is closer at these finite sizes. All fail 5%.** The local differential limit does not justify applying a continuum Green function at the tested finite densities. Even with the same paired permutation, separable and flat results differ because the continuum sources and sampled coordinate values differ. By contrast their order-only actions and determinants agree exactly. A direct matrix check at n=64 caught a prefix-index error before producing trials. The corrected strict rectangle count matches the square of the incidence matrix.

### Paired action and matter response

Use the [contact-retaining prescription](../LAW-0339/sjorders.md) with G from the running rule and one complex scalar. Let $Z=e^{iA}\det F$. The following contrasts at n=256 average the observable at t=±.4, subtract the flat reading, and divide by .16. These are finite-amplitude changes. They are neither derivatives nor an anomaly extraction.

|Profile|m²|A|log modulus of det F|Recorded weight, squared modulus|Real Z|Imaginary Z|
|---|---:|---:|---:|---:|---:|---:|
|A|0|.247 ± .212|.0392 ± .0182|.1020 ± .0468|−.017 ± .032|−.231 ± .166|
|B|0|.684 ± .226|−.0317 ± .0173|−.0813 ± .0440|.118 ± .049|−.679 ± .174|
|A|1|.247 ± .212|.0157 ± .0054|.0335 ± .0116|−.137 ± .107|.170 ± .123|
|B|1|.684 ± .226|−.0073 ± .0051|−.0154 ± .0108|−.442 ± .121|.462 ± .126|

All measured effective sizes $(\sum |Z|^2)^2/\sum|Z|^4$ exceed 11.9 out of 12, and all coherence ratios $|\sum Z|/\sum |Z|$ exceed .98. At n=64 the profile B log modulus changes are unresolved. At n=256 the two signs of response across A and B are resolved in these nominal intervals. The action weighted by the squared modulus is also reported in the log. For massless profile A+ its mean moves from 4.00671 to 4.00634. These are small ensembles, with no correction for multiple comparisons. The limit of the unweighted action does not prove an unchanged geometry distribution with quantum matter.

Run python -B geometry.py and redirect stdout to geometry.log. Rows in geometry.dat give n, independent draw, profile, m², three retarded relative errors in order j=1,0,−1, and A. Through n=256 the remaining entries are log modulus of det F and the real and imaginary parts of its unit phase. The same square, axes, density, mass scale, sources and coordinate standards are supplied throughout. The causal intervals determine the operator at a given regulator. Physical lengths and durations remain unselected, compatible with an equal-record fundamental metric.
