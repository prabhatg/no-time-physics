# Infinite null valence with finite smeared noise

[Forecast](receiver-plan.md) · [Bounds](receiver.py) · [Arb](receiver.log) · [Boost audit](frame.md) · [Reverse incidence](rays.md)

Fix one receiver. Draw independent Poisson arrivals from the entire past cone with intensity $\kappa dE$, where $dE=\theta(t)\delta(t^2-r^2)d^4x/(2\pi)=r\,dr\,d\Omega/(4\pi)$ in lookback coordinates. This is Lorentz invariant about the receiver. No finite nonempty sample of directions has an invariant distribution. Selecting a uniform member conditional on nonemptiness would give a rotationally uniform direction. A boost with speed v changes the forward cap probability to $(1+v)/2$. [Lean](LagLaw.lean) checks the aberration sign and contradiction given the uniform cap law. The passage from a finite random set to a random direction and the uniformity argument are analytical. The invariant process instead has infinitely many arrivals and finite count on compact regions.

## Two generations

For each first predecessor y draw an independent earlier cone of z sites with the same rate. From each z draw independent forward pilots restricted to the receiver's past. N counts those pilots. The invariant cone inside the z-to-receiver diamond has measure $\tau^2/8$ by going to its rest frame. Thus $N\sim{\rm Poisson}(\kappa\tau^2/8)$, and $x=2m^2/\kappa$ in the earlier Laguerre rule
$$
h_n(x)=\sum_{j=0}^n\frac{(-x)^j(n)_{\downarrow j}}{j!(j+1)!}
=\frac{L_n^{(1)}(x)}{n+1}.
$$
[Lean generating](LagLaw.lean) proves for every n the Cauchy coefficient identity $h_n(x)/n!=[u^n]\left[e^u\sum_{j\ge0}(-xu)^j/(j!(j+1)!)\right]$ using real formal coefficients. Absolute convergence by the ratio test gives $\mathbb E h_N=2J_1(m\tau)/(m\tau)$ with value one at zero. Its uniform bound is $e^{x/2}$ by [the Laguerre inequality](https://dlmf.nist.gov/18.14.E8).

For a compact bounded drive f use the estimator
$$
X_f=\frac1\kappa\sum_y\left[f(y)-\frac{m^2}\kappa\sum_{z\prec y}h_{N(z)}(x)f(z)\right].
$$
The inner sum denotes second-generation incidences only. The two-step mean uses $E*E=\theta(t-r)/(8\pi)$, with the same Bessel factor for every path to a fixed z. This gives the [retarded Klein–Gordon mean](../LAW-0343/kernel.md) at any m and Laplace transform $1/(s+m^2)$ at positive squared Euclidean momentum. The unit positive spectral atom and absence of growing poles are mean results. The mass, the null measure and κ were supplied. A random field on all receivers jointly has not been constructed. Events are rooted samples with ancestry and ambient comparisons, not a homogeneous sprinkling.

Put $H_y=\int dE_y(z)\,\mathbb E h_{N(z)} f(z)$, with the endpoint receiver implicit. Poisson second moments conditional on the first generation give the exact formula
$$
\mathrm{Var}(X_f)=\frac1\kappa\int dE(y)|f(y)-m^2H_y|^2+
\frac{m^4}{\kappa^2}\int dE(y)dE_y(z)\,\mathbb E |h_{N(z)}|^2 |f(z)|^2 .
$$
The first term retains the shared y covariance. The second uses independent pilot marks. All integrals are finite on a compact source window because positive leg times add and the Laguerre envelope is finite for fixed m,κ. This is **classical sampling variance** for a driven response. The quantum state needs a separate construction.

## How many arrivals?

Use the LAW-0342 shell. In units of L let $k=a/L$, $v=t+r\in[1,1+k]$, $u=t-r\in[0,k/4]$, angular fraction $b=k^2/4$. For uniform or ramp drives $f=(j+1)((v-1)/k)^j$, j=0 or 1. Set $K=\kappa L^2$. Direct mean and unnormalized second moment are
$$
I=\frac{bk}4(1+k(j+1)/(j+2)),\qquad
S=\frac{bk}4(j+1)^2[1/(2j+1)+k/(2j+2)] .
$$
The massless relative SD is $\sqrt{S/K}/I$, fixing the exact threshold. For $mL\le1$ use $J=b k^2(1+k)^2/64$, $J_2=J(j+1)^2/(2j+1)$. These bound the $E*E$ integrals with f and its square since its volume element is $b(v-u)^2du\,dv/16$. The mean exceeds or equals $I-J$ by the disk Fourier bound on the Bessel factor. Every path segment has time below 2 in these units. Cauchy–Schwarz gives $\int dE\,|H_y|^2\le2J_2$. Hence
$$
{\rm RSD}^2\le\frac{(\sqrt S+\sqrt{2J_2})^2/K+e^{2/K}J_2/K^2}{(I-J)^2}.
$$
The code allocates half the variance tolerance to each numerator term and checks both by interval arithmetic. These are sufficient rates for the massive test. They need not be optimal.

|L, aperture|Drive|Massless threshold κℓ²|Sufficient κℓ² through mL=1|RSD upper bound at κℓ²=1 through mL=1|
|---|---|---:|---:|---:|
|1 m, 1 mm|Uniform|4.642e−55|9.494e−55|6.890e−31|
|1 m, 1 mm|Ramp|6.189e−55|1.266e−54|7.956e−31|
|1 fm, 1 fm|Uniform|3.097e−34|2.219e−33|3.331e−20|
|1 fm, 1 fm|Ramp|3.902e−34|2.543e−33|3.566e−20|

Entries round upward with $\ell=1.616255\,10^{-35}$ m / 3. At the exact uniform threshold the expected number of useful arrivals is a million. Over [2048 draws](counts.dat) the relative RMS was .001025, with empirical 2.5 and 97.5 percentiles of the normalized reading .998069 and 1.002105. At mean .25, 1573 of 2048 readings were silent. Rows in the file are raw counts in low then high dose order. A rate choice makes the law quiet by supplying many events. At fixed positive mL the two physical lengths represent different masses. At arbitrarily large mL the above precision guarantee does not apply.

## Curvature and species

In a convex normal neighborhood use $K=-\Box_g+m^2+\xi R$ with signature −+++. The direct retarded measure has density $U\delta(\sigma)/(4\pi)$ on the forward sheet in the invariant spacetime volume, with U the square root of the Van Vleck determinant and σ half signed squared geodesic interval. In normal coordinates $U=1+R_{\mu\nu}z^\mu z^\nu/12+O(|z|^3)$, giving $[\Box U]=R/6$. The transport equation cancels the delta derivative. The remaining coincidence residual is $m^2+(\xi-1/6)R$. The corresponding leading interior amplitude is its negative divided by $8\pi$. This is a local expansion of the [direct and tail decomposition](https://arxiv.org/pdf/1910.02924#page=5). All ξ share the same direct coefficient. Requiring **no extra curvature tail at coincidence**, besides the mass insertion, selects 1/6 where R is nonzero. This does not imply absence of scattering tails in general curved spacetimes. On conformally flat backgrounds the conformal massless propagator has only direct support. A BD inverse needs an extra scalar potential R/3 there. Neither a cloud of direct rays alone nor its normalization fixes the decision to exclude or add that tail. The [spectral test](bridge.md) can distinguish choices under further hypotheses.

For the [vacuum shear screen](../LAW-0343/gravity.md), take invariant intensity times the above curved direct measure. Since the direct distribution is $\delta(S)/(4\pi D)$ there, changing to transverse slopes gives $D\,dU\,d^2w/(4\pi)$ for the integrated kernel. The same strongest test therefore gives point ratio $U/D=1.44858$ and integrated ray weight $D/U=.69033$ relative to flat slopes. A screen of invariant direct measure A now receives a Poisson count of mean κA with RSD $1/\sqrt{\kappa A}$. No decay frame enters. The slope chart is a parametrization. Supplying the curved ray measure already incorporates the area Jacobian. This does not recover focusing dynamically or derive Newton's constant.

For the earlier local reciprocal bath in flat space its mean kinetic argument stays s. The Y-only line keeps $m=\sqrt6/k$ and $Z_Y=6/(3+M)$, with X overlap zero. The relative determinant still has leading log integrand $-24/[(1+M)s^2]$ and hence the [prior logarithmic vacuum divergence](../LAW-0341/matter.md). A smooth Hadamard modification of state changes finite terms, not the universal short-distance counterterms of that local model. A non-Hadamard prescription has no such automatic conclusion. No physical cutoff or gravitational species count follows. At fixed κ the sampled squared-mark envelope for label $u=2a$ and mass squared $2a/k^2$ grows as $\exp(4a/(\kappa k^2))$. Against the earlier polynomial times $e^{-a}$ density a sufficient integrability condition is $\kappa k^2>4$. It says nothing about a trace over infinitely many independent canonical species. See [the production test](relic.md) for the extra cosmological inputs.

The published [Higgs coupling analysis](https://arxiv.org/abs/1211.0281) gives an illustrative collider upper scale $2.6\,10^{15}$, far above either scalar coefficient. A fixed order-one coefficient at the relevant inflationary scale would be incompatible with a hypothesis demanding a very large coefficient at that same scale. The calculation supplies neither the Higgs identification nor its running. It cannot exclude all [variants of Higgs inflation](https://arxiv.org/abs/1712.04477).
