# Correlated fluctuations of an actual massive field on a single order

[Protocol](noise-plan.md) · [Arb calculation](noise.py) · [All bounds](noise.log)

**Result.** For any fixed finite layer list, fixed causal time extent T, bounded deterministic source and fixed mass, the standard deviation of the **full retarded solution** at one inserted detector is $O(\ell T)$ as the event spacing ℓ tends to zero. Below we give finite constants, a massless narrow-cap asymptotic and positive lower bounds on the mean for specific mass ranges. All four primary lists pass the .001 relative SD screen for both positive profiles and four prescribed physical scales at $mL=0,.1,1$. The bounds are about sampling fluctuation. They say nothing about an unstable pole at late times, systematic bias for a general source, or a physical detector's quantum and preparation noise.

## Model

Use flat 3+1 spacetime and a homogeneous Poisson process of intensity $\rho=\ell^{-4}$. Insert only the receiver. In lookback coordinates $t,R,u=t-R,v=t+R$ and angle θ to a prescribed axis, the source support is
$$
L\le v\le L+a,\qquad 0\le u\le a/4,\qquad
1-\cos\theta\le a^2/(2L^2),\qquad 0<a\le L .
$$
Use U with $f=1$ there, or R with $f=2(v-L)/a$. Set f to zero elsewhere. The angular fraction is $p=a^2/(4L^2)$. All intervening points enter the counts regardless of source membership.

Write $\alpha=\pi/24$, $j=1/(2\pi\sqrt6)$, $c=j\ell^2$. For an edge of proper separation τ let $I$ be its open causal interval, $V=\alpha\tau^4$ its volume, $s=\rho V$ and N its event count. Define $G_0=c\,b_N$ on strict causal pairs and zero elsewhere. Complete a finite real list b by zeros. For a unit impulse normalization require
$$
w_i=4^{-i}\binom{2i}{i},\qquad \sum w_i b_i=1.
$$
Use the exact solution
$$
\Phi_m=[G_0(I+m^2G_0)^{-1} f]_{\rm detector}
=\sum_{n\ge1}(-m^2)^{n-1} X_n,\qquad X_n=(G_0^n f)_{\rm detector}.
$$
T bounds the lookback of every emitting site in any one fixed Lorentz frame. The relevant Poisson cone is finite, hence the series terminates per realization. This proof uses the full ensemble including empty and wholly blocked trials. Put
$$
W(s)=e^{-s}\sum b_i s^i/i!,\qquad
U_b=\sum w_i|b_i|,\qquad Q_b=\sum w_i b_i^2,\qquad
A_1=\sum |b_i|,\quad A_2=\sum b_i^2 .
$$

## Direct noise and narrow-shell scaling

For $k=0,1,2$ put $M_k=(\pi p\sqrt6/(2\ell^2))\int_L^{L+a} v f(v)^k\,dv$ (use 1 for the zeroth power). The leading direct mean is $\mu_0=cM_1$. Let
$$
d_0=\frac{(2/L+4/a)\ell^2}{2\alpha\sqrt6 L}.
$$
The direct mean divided by $\mu_0$ differs from one by at most $A_1d_0$. Indeed after replacing $(v-u)^2$ by $v^2$ and extending u to infinity, the radial integral of $e^{-s}s^i/i!$ is $w_i\sqrt6\ell^2/v$. The discarded fraction of the radial measure is bounded pointwise by $(2/L+4/a)u$. The corresponding first radial moment is $\ell^4/(2\alpha v^2)$ for every i. The same substitution in the variance diagonal gives an error at most $A_2d_0 M_2$ about $Q_b M_2$ in units of $c^2$.

Choose $0<r<1$, $B\ge\sup_i r^{-i}|b_i|$, $E\ge\sup_i r^{-i}|b_{i+1}-b_i|$, $\kappa=(1-r^2)/2$. In the primary tests $r=1/2$. With $q=3z^2-2z^3,\ z=a/(L+a)$, the direct variance obeys
$$
\left|\frac{\operatorname{Var}\Phi_0}{c^2}-Q_b M_2\right|
\le A_2 d_0 M_2+\|f\|_\infty^2 M_0
\left[4\sqrt2 B^2 q+12E^2 (a/L)\kappa^{-5/2}\right].
$$
Here the comparable-pair constant uses $r=1/2$. For comparable inserted sites x and y with y between x and the detector, the additional-site joint moment and the product of separate means are each bounded in absolute value by $B^2e^{-s_x/2}$. Integrating over both orientations, the [previous cap-volume calculation](../LAW-0341/link.md) gives $2\rho^2\int_{\rm shell}e^{-s_x/2}|I_x\cap\mathrm{shell}|\,dx\le 2\sqrt2 q M_0$. The factor relative to the previous exponent one follows by rescaling the first s moment.

For incomparable x,y the counts contain a common Poisson variable of mean $h=\rho|I_x\cap I_y|$. Interpolate that mean from zero to h at fixed marginals by reducing the two private means accordingly. Differentiation of the Poisson series replaces the two scores by their forward differences. Cauchy–Schwarz bounds the derivative by $E^2 e^{-\kappa(s_x+s_y)}$. This controls signed covariances without assigning independent ranks.

To integrate the result let $T_z$ be the integral of $e^{-\kappa s_x}$ over shell points x with $z\in I_x$. For the lookback coordinates $(u_0,v_0)$ of z the angular cap gives
$$
T_z\le\frac{6a}{\kappa\rho(v_0-u_0)},\qquad
\int_{I_x}\frac{dz}{v_0-u_0}\le\frac{3 V_x}{v-u}.
$$
Indeed $2R_xR_z(1-\cos\theta_{xz})\le(u-u_0)(v-v_0)$ by causality. For integration in x its angular volume factor is at most $(\pi/2)v^2u/(v_0-u_0)$ before the exponential. Integration of u from zero to infinity yields the first inequality. For integration in z divide its angular volume factor by $v_0-u_0$, bound by $(\pi/2)(v-v_0)(u-u_0)/(v-u)$ and integrate over the rectangle. Expanding only one factor of $T_z^2$ and bounding the other, using $v-u\ge3L/4$, gives $\rho^3\int T_z^2 dz\le 12(a/L)\kappa^{-5/2} M_0$. These calculations include blockers outside the source.

Consequently at $a/L\to0,\ \ell^2/(aL)\to0$,
$$
\frac{\operatorname{SD}\Phi_0}{|\mathbb E\Phi_0|}
\sim \frac{\sqrt{Q_b M_2}}{M_1}.
$$
On the uniform source the factors relative to bare links are $1,\sqrt6,\sqrt{17},\sqrt{39.5}$ for J=(1), D=(2,−2), S=(3,−4), Q=(3,−7,4). The ramp adds a factor $\sqrt{4/3}$ in the narrow limit. Signed cancellation in the mean does not cancel the diagonal contribution to this order of the variance.

## Full massive solution · a finite-horizon bound

The following absolute estimate needs only the time bound T and a bounded deterministic input. With $\kappa'\in(0,\kappa)$ set
$$
F=1/\sqrt{\kappa'},\quad d=E/B,\quad H=\frac{18\pi\sqrt6}{4\kappa^{5/2}}.
$$
Then
$$
\begin{aligned}
\operatorname{SD}\Phi_m &\le \|f\|_\infty \ell T B (S_{\rm shared}+S_{\rm disjoint}),\\
S_{\rm shared}&=\sqrt{Fj/2}\left(1+\frac{d}{\sqrt{2e(\kappa-\kappa')}}\right)
e^{m^2 B\sqrt{Fj/2}\ell T}\cosh(m T\sqrt{FB}),\\
S_{\rm disjoint}&=2j\sqrt H\,d\,\frac{1+\cosh(2m T\sqrt{B/\sqrt\kappa})}{2}.
\end{aligned}
$$
The first term allows coincidences of integration sites, including any common site inserted in both paths. The second allows rank changes on different paths even when they have no common vertices other than the receiver. All constants below include the response normalization. The primary evaluation uses $\kappa=3/8,\ \kappa'=1/4$.

### Proof by paired paths

For fixed n apply the Poisson add-one inequality $\operatorname{Var}X_n\le\rho\int\mathbb E|D_z X_n|^2 dz$, as in [LAW-0341](../LAW-0341/chaos.md). Split $D_z X_n$ into new chains using z as a vertex and old chains having z in one open edge interval. The latter uses the first difference of that edge's score. Edge intervals of one chain are disjoint. Use the triangle inequality in joint mean square for these two types.

Expand each square by pairing two chains. Integrating over distinct sampled vertices contributes $\rho$ per vertex by Poisson insertion, counting a shared vertex only once. This follows from canceling the falling factorial in the conditional sum given the Poisson count. Once all vertices are fixed, take absolute values. Cauchy–Schwarz between the chains gives an envelope
$$
(cB)^{2n}\exp[-\kappa(\sum s_i+\sum s'_i)]
$$
times $\|f\|_\infty^2$, with an extra $d^2$ for the two changed ranks. This uses the Poisson generating function of $r^{2N}$ along the disjoint edges of each chain. Any extra inserted vertices can only decrease that envelope.

**Shared vertices.** For l shared among the n sites other than the receiver, the coincidence pattern costs at most $\binom nl^2$, since common sites must occur in the same order. The new-vertex case marks one of these l positions and already integrates that site with intensity ρ. For a changed-rank pair with l≥1, integrating z gives at most the lesser of the two total edge volumes times ρ. This is at most half the sum of all s's. Reserving $\kappa-\kappa'$ of the exponential absorbs it at cost $1/[2e(\kappa-\kappa')]$.

A single edge at time difference t integrates in space to at most $B F t$ with measure $\rho cB e^{-\kappa's}d^3\mathbf x$. To see this replace $4\pi R^2dR$ by $2\pi t\,d(t^2-R^2)$ in absolute value. Integration over p successive edge times in the horizon T then gives $U_p=(FB T^2)^p/(2p)!$ by the simplex integral. For the paired chains, retain all edges of the first chain. In the second keep the incoming edge in lookback order at each unshared vertex, dropping the exponential on edges ending in shared vertices and keeping their coefficient cB. With first-chain sites fixed, integrate the retained second-chain spatial coordinates from the last back to the first. Each time gap is bounded by the gap to the previous **unshared** site or receiver after dropping shared sites. Their ordered time integral is therefore bounded by $U_{n-l}$. Integrating the first chain now gives $U_n$. This proves a squared bound proportional to
$$
\binom nl^2 U_n U_{n-l}(cB)^l.
$$
Multiply by l for the marked vertex or by $d^2/[2e(\kappa-\kappa')]$ for a changed rank. Take square roots term by term, using $\sqrt l\le l$ and $1\le l$. The bound
$$
\frac{\binom nl}{\sqrt{(2n)!(2n-2l)!}}\le\frac{1}{l!\,2^{l/2}(2n-2l)!}
$$
follows by $\sqrt{(2i)(2i-1)}\ge\sqrt2 i$. Summing with the factors $m^{2(n-1)}$ gives the stated shared term by the exponential series in l with a factor l and the cosh series in $n-l$.

**No common vertices.** Only two affected edges need coupling. For fixed start x let $T_x(z)$ integrate $e^{-\kappa s}$ over earlier endpoints whose open interval with x contains z, with null extent up to $2T$. Applying the previous cap bound with v width $2T$ and expanding one factor yields
$$
\int T_x(z)^2 dz\le H\ell^{10}(2T)^2.
$$
Indeed with $U=2T$ the right side before integration is bounded by
$$
\frac{18 U}{\kappa\rho}\frac\pi2\int_0^U dv\int_0^\infty du\ \alpha v^3 u^2 e^{-\kappa\rho\alpha v^2u^2}.
$$
This establishes the constant H. Cauchy–Schwarz gives the same bound for products with arbitrary translated starts. The two affected edges, including insertion measure and endpoint factors, thus cost at most $(2jB\sqrt H\,\ell T)^2$ before $d^2$.

For an affected edge after p earlier steps of a path in lookback ordering, first integrate the suffix of length $n-1-p$ with full horizon T. Bound the common-edge cost as above, then integrate the preceding p steps. Both ordinary subpaths may now use $\kappa$ rather than $\kappa'$. Summing over p and over the analogous position on the other path, then taking the square root, gives the multiplier
$$
\sum_{p=0}^{n-1}
\frac{(BT^2/\sqrt\kappa)^{n-1}}{(2p)!(2n-2-2p)!}.
$$
The series with weights $m^{2(n-1)}$ is $\cosh^2(m T\sqrt{B/\sqrt\kappa})$. This proves the disjoint term. All sums are bounded before allowing arbitrary chain length. Alternatively the absolute series is bounded by a constant times $(1+N_{\rm cone})\exp(m^2 cB N_{\rm cone})$ with all finite moments at fixed spacing. This justifies the mean-square limit. The bound is continuous at m=0.

## A nonzero denominator under mass feedback

Using the same disjoint-interval independence, the mean of $X_n$ is $K^{*n}*f$ at the detector, where $K(\tau)=j\ell^{-2}W(\alpha\tau^4/\ell^4)$ on the forward cone. Let $D=\sqrt{a(L+a)}/2$, the largest source proper separation, and $C=9BU_b$. For any timelike separation τ the two-step mean satisfies
$$
|8\pi K^{*2}(\tau)-1|\le C\ell/\tau .
$$
To verify it put $x=\tau_1^2,\ y=\tau_2^2$ at an intermediate site in the rest frame. Its volume measure is $(\pi/2)\sqrt{1-2(x+y)/\tau^2+(x-y)^2/\tau^4}\,dx\,dy$ on $\sqrt x+\sqrt y\le\tau$. Extend the square-root factor by zero off-domain. It differs from one by at most $\sqrt2(\sqrt x+\sqrt y)/\tau$. In x the signed kernel has integral $1/(2\pi)$ and the absolute integral is at most $U_b/(2\pi)$. The half-moment $2\pi\int\sqrt x|K(\sqrt x)|dx$ is at most $3B\ell$ by Cauchy–Schwarz with $|W(s)|\le B e^{-(1-r)s}$ for the primary r=.5. For the sharp supplemental list use instead the exact half-moment bound given below. Combining gives the inequality since $6\sqrt2<9$.

The same two-invariant volume gives
$$
\int_I |K(\tau_1)|\le U_b\tau^2/8,\qquad
\int_I |K(\tau_1)|/\tau_2\le U_b\tau/2.
$$
For the first, the square-root factor is bounded by $1-y/\tau^2$ on its domain. For the second use one as the bound. Thus $8\pi|K^{*3}|\le U_b(D^2/8+C\ell D/2)$ throughout the relevant region. Also $\int |f|/(8\pi\mu_0)\le D^2/4$ and $\int |f|/\tau/(8\pi\mu_0)\le D/2$ by bounding $(v-u)^2$ by $v^2$ in the shell. Positivity of the source here is important.

For the primary lists take $r_m=m^2 U_bD^2/8<1$. Every step after the third is bounded in supremum norm using the first interval inequality. Hence
$$
\frac{\mathbb E\Phi_m}{\mu_0}\ge 1-A_1d_0-m^2\left[\frac{D^2}4+\frac{C\ell D}2+\frac{D^2}4
\frac{r_m+m^2 C\ell U_b D/2}{1-r_m}\right].
$$
Together with the finite-horizon SD bound this yields the primary relative estimates.

## Supplemental sharp-line envelope

This extension followed the original scoring. Impose the exact normalization above and allow each coefficient of $(5,-25,36,-16)$ to vary by at most .001. The script checks $U_b\le37$, $A_1\le83$, $r=.8$, $B=57$, $E=82$, giving $\kappa=.18$. Take $\kappa'=.09$. The half-moment bound still holds since the absolute zeroth and first moments of $2\pi K$ in x are at most $U_b$ and $\ell^2 A_1/(2\alpha\sqrt6)$, giving $\sqrt{37\cdot83/(2\alpha\sqrt6)}<3\cdot57$.

Group the mean tail in pairs. Let
$$
O=m^2 U_b(D^2/8+C\ell D/2),\qquad
P=m^4(D^2+2C\ell D)^2/16.
$$
The square-root rest-frame factor is at most one. Integrating the two bounds $1+C\ell/\sqrt x$, $1+C\ell/\sqrt y$ over the square up to $D^2$ shows $8\pi m^4|K^{*4}|\le P$. With one factor replaced by one this also gives $m^4\int_I|K^{*2}|\le P$. Thus for the higher odd and even chains the previous geometric factor $(r_m+m^2 C\ell U_bD/2)/(1-r_m)$ is replaced by $(O+P)/(1-P)$ whenever $P<1$.

To tighten the time horizon, the unboosted value $T_0=(L+5a/4)/2$ can be replaced by the smaller of itself and
$$
T_1=\sqrt{(L+a)[a/4+(L+a)a^2/(4L^2)]}.
$$
Indeed the optical-axis null components obey $t+R\cos\theta\le L+a$ and $t-R\cos\theta\le a/4+(L+a)a^2/(4L^2)$. A single boost balancing these caps gives the claimed time bound for the whole source. It leaves the Poisson law, causal intervals, scalar gain and their moments invariant. This is a proof technique for these specific profiles. No extra synchronization or postselection occurs.

## Numerical verdict and scope

At $\ell=1.616255\times10^{-35}$ m / 3, the following entries are rounded-up **relative SD upper bounds** for S=(3,−4). The mass is in inverse length units. All evaluations use [512-bit Arb arithmetic](noise.log). The direct column uses the separate diagonal and covariance calculation. The massive columns use the full chain bound.

|L|a|Uniform direct|Uniform mL=.1|Uniform mL=1|Ramp mL=1|
|---:|---:|---:|---:|---:|---:|
|1 m|1 mm|8.85e−31|1.13e−24|9.58e−24|1.92e−23|
|1 m|1 μm|2.27e−26|1.13e−15|9.53e−15|1.91e−14|
|1 m|1 nm|7.17e−22|1.13e−6|9.53e−6|1.91e−5|
|1 fm|1 fm|4.29e−19|1.91e−18|1.42e−15|2.56e−15|

All 96 primary cases pass, with worst upper bound .00021544 for Q on the 1 nm ramp at mL=1. The log includes Chebyshev upper bounds for the probability of a relative deviation of .001 from the mean on one realization. The sharp-line extension passes throughout $0\le mL\le1$ by monotonicity of the upper bound, for the **bare mass used in the recursion**. Its worst bound is $5.70\times10^{-6}$ on the 1 fm ramp, and the 1 nm ramp bound is $1.62\times10^{-9}$. The boosted and regrouped bounds used in this exploratory extension cannot be compared to the original bounds to rank actual noise.

For fixed positive mL these are physically specified *scale tests*. Holding mL at one across the two distances changes the physical mass. The estimate can become exponentially uninformative for large mL, and a small relative SD around an incorrect or growing mean would still miss the field target. No estimate here applies directly to a real electron at laboratory separation or proves the presence of a spinor, a new massive pole or confinement. The density, physical scales, test shell, direction, smearing of the source and time reference are supplied. A fundamental metric producing the same order statistics survives.

Run `python -B noise.py > noise.log` in the study directory. The analytical inequalities are independent of the finite pulse simulations.
