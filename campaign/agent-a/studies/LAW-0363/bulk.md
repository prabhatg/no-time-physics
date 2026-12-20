# Composition on the same history

[Forecast](protocol.md) · [Mean response](bulk.py) · [Scale sweep](bulk.log) · [Inverse calculation](solve.py) · [Six comparisons and eight repairs](solve.log) · [Independent sampling](sample.md)

## One dynamics, two candidate readers

With signature −+++ take the scalar action
$$
 S=\int dV\,[-(\nabla\phi)^2/2-\xi R\phi^2/2+f\phi].
$$
Use its retarded solution with zero prior data. A minimally gauge-covariant complex version would require transport along links. The test here is a neutral linear mode or one in a trivial background connection. A real source can exchange stress with the field. A full conserving matter and gravity model would have to include source, supports and detector.

For points sprinkled independently with intensity $\rho=\ell^{-4}$ per physical four-volume, let A be strict link adjacency and N the open-interval count. The candidate *integrated* response P and equation D are
$$
 P=\frac{\ell^2 A}{2\pi\sqrt6},\quad
 D=\frac4{\sqrt6 L^2}(I-T),\quad
 T_{xy}=\epsilon E[c_J\mid N_{xy}],\quad
 J\sim {\rm Bin}(N_{xy},\epsilon),\quad
 \epsilon=(\ell/L)^4,
$$
where T is strictly retarded, $c_0,\ldots,c_3=1,-9,16,-8$ and other entries vanish. Records on a single order are $(Pf)_x,(DPf)_x,(D^{-1}f)_x$. We ask whether the same dynamics predicts all three. Finite D has a diagonal and P does not. [Even adding a contact](recent.md) cannot fix the worst-case inverse. The smooth-source test is more permissive.

## The average that does factor

Insert a deterministic observation point. In a product of strict retarded entries use the Poisson factorial moment formula to insert each ordered tuple and integrate it against $\rho\,dV$ per event. Consecutive open intervals in a chain are disjoint by transitivity. Other inserted chain vertices do not enter them. Counts are independent, including when two intervals share an endpoint. The convolution kernels per invariant integration volume are therefore
$$
 \bar P(x,y)=\frac{e^{-V_{xy}/\ell^4}}{2\pi\sqrt6\,\ell^2},
\qquad
 \bar T(x,y)=L^{-4}e^{-v}(1-9v+8v^2-4v^3/3),\quad v=V_{xy}/L^4 .
$$
They vanish outside the causal past. In particular
$$
 E[(DPf)_x]=d[(I-\bar T)\bar P f]_x,\qquad
 E[(D^{-1}f)_x]=d^{-1}\sum_{j\ge0}(\bar T^j f)_x,\qquad d=4/(\sqrt6 L^2).
$$
At fixed positive scales and finite volume, replacing the conditional weight by its absolute upper bound $16\epsilon$ bounds order j by $\|f\|_\infty(16V_{\rm past}/L^4)^j/j!$ before the overall prefactor. Ordering cuts the unrestricted product measure by at least j factorial. This justifies interchanging expectation and sum. The second result is the retarded inverse on continuum test functions. It says nothing about inverses of matrices whose random sites were aligned by rank, about determinants, or about fixed-total ensembles. [The rank-aligned example](rival.md) gives opposite signs. Earlier studies [0302](../LAW-0302/README.md) and [0361](../LAW-0361/links.md) already used path factorization.

Nor does this identity remove fluctuations. For example, two prescribed empty intervals of volumes U,V and overlap B have joint probability $\exp[-\rho(U+V-B)]$ if neither contains an inserted point, and zero if emptiness is forbidden by one. Their correlation relative to independent emptiness is multiplied by $\exp(\rho B)$. The same decomposition into three independent disjoint counts with generating function $\exp[\rho((U-B)(s-1)+(V-B)(t-1)+B(st-1))]$ handles general layer weights, with extra powers of s,t for forced interior marks. Squaring a sum requires shared-vertex terms as well. The [simulation](sample.log) measures variance at a single finite dose. No proof of suppression at small ℓ is available.

## The continuum obstruction

In the flat spatial metric $a(t)^2(-dt^2+d\mathbf x^2)$ use the [independently derived null factor](null.md)
$$
 H(t,s)=\frac{a(t)a(s)}{\sqrt{6\int_0^1u(1-u)a(s+u(t-s))^4\,du}} .
$$
The weak direct transmission is the conformal scalar Green function multiplied by H on the light cone. This is a statement about the distribution tested against smooth probes. On a fixed compact region bounded away from a vanishing scale factor, changing the radial variable to $(T^2-r^2)/\ell^2$ bounds the angular integral by a constant times $T=t-s$. Thus the additional past-time integral is dominated even as $T\downarrow0$.

Let the observation time be 0 with $a(0)=1$, start at −1 and use the spatial Fourier mode k of $f(s)=(1+s)^n$. Set $S(T)=\sin(kT)/k$ with $S=T$ at k=0. Angular integration gives
$$
 y(t)=a(t)(P_0 f)(t)=\int_{-1}^t S(t-s)H(t,s)a(s)^3 f(s)\,ds.
$$
The continuum mean scalar layer equation, where the [local-limit assumptions](https://arxiv.org/abs/1510.04656) apply, is $D_{1/2}=-\Box+R/2$, with $R=6a''/a^3$. Conformal conjugation maps it to $\partial_t^2+k^2+2a''/a$ acting on y, divided by $a^3$. Since $S(0)=0$, $S'(0)=H(t,t)=1$, differentiation yields at the tip
$$
 (D_{1/2}P_0-I)f=
 \frac{R}{3} P_0f+
 \int_{-1}^{0}a(s)^3 f(s)
 [2H_t\cos(kT)+H_{tt}S(T)]_{t=0}\,ds .
$$
The first term is the 0362 forecast in a constant-curvature example. The second measures transport. This derivation takes the high-density link limit before applying the smooth equation. The joint finite-scale sweep tests whether the limits appear compatible. There is no uniform interchange theorem here.

|a(t)|n, k|Curvature term|Transport term|Sum|
|---|---|---:|---:|---:|
|1|6,0 and 8,4|0|0|0|
|1/(1−.6t)|6,0|.018150|0|.018150|
|1/(1−.6t)|8,4|.010860|0|.010860|
|1+.6t|6,0|0|−.010054|−.010054|
|1+.6t|8,4|0|−.005417|−.005417|
|1−.25t²|6,0|−.016886|−.010047|−.026933|
|1−.25t²|8,4|−.009563|−.004870|−.014434|

Both radiation residuals exceed the .001 screen in magnitude. **No choice of constant ξ can fix this case.** More generally a regular scalar potential in the wave equation adds a tail but leaves the leading light-cone coefficient fixed. Another local test uses the two numbers required of a tip mass shift to cancel the radiation defects. Their magnitudes are roughly .852 and .747 in inverse squared conformal depth. A single added tip multiplication cannot cancel both. A nonlocal correction or modified principal operator is a different hypothesis.

## Checking the calculation

The horizon for the tip is one conformal time unit. The chosen drive vanishes with its first five derivatives at the starting boundary and is constant or a plane wave in space on the sampled cone. A smooth cutoff just beyond the cone does not affect it. No box periodicity or infinite-past regulator enters.

For t,s at separation T and coordinate radius r, put $\sigma=T^2-r^2$. The boosted diamond gives $V=\pi\sigma^2 E[a((t+s)/2+Tq+r z)^4]/24$. In the unit rest diamond q is centered time and z an axial coordinate. Odd moments vanish. For even m,p their joint moment is
$$
 E[q^m z^p]=\frac{192\,{\rm B}(m+1,p+4)}{2^{m+p+4}(p+1)(p+3)}.
$$
This follows from the uniform spatial ball of radius $1/2-|q|$. It gives exact polynomials for flat, radiation and the negative case. For de Sitter with expansion rate h=.6 the [exact volume](https://arxiv.org/abs/0706.0603) is $4\pi[\log(1+B)-B/(1+B)]/(3h^4)$ with $B=h^2a(t)a(s)\sigma/4$. To avoid cancellation use terms 2 through 14 of $\sum y^j/j$ at $y=B/(1+B)$. Here $y\le .09/1.09$, so the omitted absolute bracket is bounded by $y^{15}/[15(1-y)]$.

The integration uses $4\pi r^2\,{\rm sinc}(kr)$, physical $a(s)^4$ and smooth variable changes in [bulk.py](bulk.py). The exterior D kernel involves large signed cancellations. Initial 44 and 64 node grids gave −2.9319 and .9324 in a flat refinement where the resolved answer is .99727. These failures are reproduced. Increasing only the radial order did not suffice. The final outer grids have 164 and 196 nodes per variable with long-double Legendre refinement. Inner link grids use 48×72 and 60×88. All [paired differences](bulk.log) in both outputs pass the 2e−5 absolute screen. The smallest original refinement L=.00125 missed .001 for the second de Sitter drive (error −.001009). Extending to .0009, both scale ratios and all drives have absolute errors below .00056. These are floating-point convergence checks without rigorous total error intervals.

For the [independent finite order test](sample.md) use ℓ=.15 and L=.30. The mean inverse in [solve.py](solve.py) uses a separate 32/48 degree Chebyshev interpolation of the retarded Volterra equation. Both inverse readings agree between refinements within $10^{-10}$.

|Setting|P|DP|Inverse|Largest deviation from 2,048 paired simulations|
|---|---:|---:|---:|---:|
|Flat|.00824267|.13180577|.07341655|1.43 MC standard errors|
|Radiation|.00418435|.07258147|.06521273|.50 MC standard errors|

All six pass the five-SE comparison. This validates the specified mean prescription at that dose only. The simulation used no integration scores. Its own gain-calibrated failure at .55155 is substantially larger than the limiting radiation discrepancy.

## Constructive repair and its price

First divide the direct kernel by H on each ray to obtain the conformal inverse G. Then solve
$$
 Q=G-G(R/3)Q.
$$
Multiplication by $D_{1/6}$ gives $(D_{1/6}+R/3)Q=I$. The retarded finite-time solution is unique under the smooth bounded conditions here. [Chebyshev integration and a separately integrated second-order ODE](solve.log) agree within $10^{-11}$ for all eight settings. For radiation (6,0), the curvature iteration alone leaves .011803235 while the joint repair gives .011906494. In the negative case these are .017065176 and .017177848. The correction needs the background history or an independent measurement of the normalized volumes and endpoint standards. Retarded use of the history is possible with stored records, but the single empty interval contains none of those interior marks. No autonomous microscopic repair, positive spectral state or Einstein source law is derived.
