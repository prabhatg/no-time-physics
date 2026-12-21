# Scale mixtures and the missing spectral weight

## Setting and outcome

In the flat 3+1 dimensional retarded mean model write $z=L_0^2(\mathbf k^2+p^2)$ with Laplace frequency p. Take $u=L^2/L_0^2>0$ with probability law P. In reference units the mixture is

$$G_P(z)=\int uG(uz)\,dP(u),\qquad \rho_P(s)=\int u\rho(us)\,dP(u).$$

The first formula keeps the massless residue one. The second concerns only the ordinary jump on the negative real axis, $\rho(s)=-\Im G(-s+i0)/\pi$. Use $G=1/K$, $K=(d+aDd+bD^2d)/\ell$, $D=z\partial_z$, $\ell=(1+a+b)\sqrt6/4$ from [0385](../LAW-0385/selection.md). Original BD uses $(0,0)$, five uses $(.02,.03)$. Define the separated response by mixing $u[G(uz)-\ell]$ directly if the mean contact diverges.

**No probability over positive scales gives either finite list a positive Källén–Lehmann propagator.** For the stable list even the mixed jump must be negative somewhere. For BD it can be positive everywhere. That apparent success leaves off-axis singularities. The [interval checks](cuts.log) supply both examples.

## A short proof independent of the cut

Put $f(x)=x[G(x)-\ell]$ for real $x>0$. Both lists have $f(0+)=1$, $f(\infty)=0$ and bounded f. The first limit is infrared normalization. At infinity the ordinary interior gives $G-\ell=O(x^{-2})$. To see boundedness, use the [Laplace form](../LAW-0362/asym.md) $K=(1-J)/\ell$, $J=E[\exp(-x\sqrt{U/c}/(4V))]$, $c=\pi/24$, V unit-rate Gamma shape two. The U density is exponential for BD and $e^{-U}(1.08-.32U+.12U^2)$ for five. Moving the two dilation derivatives onto the exponential density gives that polynomial. It is positive and normalized. Thus $0<J<1$ and G is decreasing and strictly convex for positive arguments by the geometric series. This also justifies the spacelike enclosures in the loop calculation.

Dominated convergence applies to $xf_P^{\rm sub}(x)=E[f(ux)]$ where $f_P^{\rm sub}$ denotes the separated propagator. Its limits are again 1 and 0. But a positive spectrum would make this quantity an integral of $x/(x+s)$ against a positive measure, hence nondecreasing. The contradiction covers even distributions accumulating at arbitrarily small scales. An explicit atom at u = 0 defined by the limiting response contributes a local massless fraction. The contradiction persists unless the fraction is one.

Finite polynomial subtractions cannot save the representation. For fixed x take $\sum_{k=0}^n(-1)^k{n\choose k}G_{\rm sub}(x+kt)$ with n above the subtraction degree and sufficient for convergence. The spectral kernel becomes $n!t^n/\prod_{k=0}^n(x+s+kt)$. As t grows this increases to $1/(x+s)$, while the left tends to $G_{\rm sub}(x)$. Monotone convergence would force an unsubtracted positive representation after all.

## Stability and its precise exception

An average of distributions supported in the retarded cone has the same support when the average exists. Absence of exponential growth requires more. Five has the [0385 zero exclusion](../LAW-0385/selection.md) and the [0386 dispersion relation](../LAW-0386/force.md). Its continuum has finite total variation by the bounds below. For $\Re p>0$ each separated scaled term is a massless resolvent plus an integral of $1/(z+t/u)$ against the same signed finite measure in t. The denominator is uniformly separated from zero on compact subsets of the slit plane. This proves holomorphy of every probability mixture there. In spatial Fourier space the retarded sine kernel for any real mass has magnitude at most elapsed time. Thus the time response is bounded by that time times $1+\|\rho\|_1$, uniformly in u. A finite contact adds only a local distribution. This is mean linear stability. A nonlinear stochastic evolution is a different question.

Original BD already has a [growing pair](../LAW-0341/pole.md), with the positive-real-part Laplace zero near $0.37559833+5.05223865i$. Even a point mass is a counterexample to unconditional mixture stability. For completeness, [the bank calculation](mixture.py) counts zeros of the BD equation relative to five on the principal sheet. On the inner circle both equations differ from their common slope-one term by less than .005 divided by their respective normalization times the radius. On the exterior their unnormalized symbols lie in the disk about 1 of radius .669. The ratio stays in the right half-plane on both arcs since $2\arcsin(.669)<\pi/2$. Cover the ratio on the upper lip using the signs of real and imaginary parts of the numerator times conjugate denominator. Successive overlapping open half-planes allow only quarter steps of −1, 0 or +1. The 92 charts give −4 quarter turns going out. Reverse the lip and double for the conjugate side. There are exactly two off-cut zeros. They are simple by conjugation and the known pair.

A pole w of residue R in G contributes $R/(z-w/u)$ after scaling. The Cauchy transform has distributional $\bar\partial$ equal to $\pi R$ times the pushforward of P along that ray. This follows by testing the elementary Cauchy kernel against a smooth compact test function. Local absolute integrability is uniform in the pole location. The conjugate ray is disjoint away from zero and the real spectrum cannot cancel it. Thus the direct physical-sheet average has off-axis support. For a continuous band the endpoint singularities replace isolated poles. An alternative contour or a future boundary condition would change the problem. For unbounded inverse lengths even the average of growing time solutions may fail to exist. The real-cut calculations for BD alone do not define an S matrix.

## Mellin test and exact sum rule

With the convention $M(q)=\int_0^\infty s^{q-1}\rho(s)\,ds$, absolute convergence gives

$$ M_P(q)=M(q) E[u^{1-q}]. $$

A negative real moment is decisive. Positive real moments alone are insufficient. The necessary **and sufficient** test for the real cut, when the Mellin integral converges absolutely on $\Re q=c$, is positive definiteness of $t\mapsto M(c+it)E[u^{1-c-it}]$. Indeed it is the Fourier transform of the finite signed log-density $e^{cy}\rho_P(e^y)\,dy$. The finite matrices at differences of frequencies must be positive semidefinite. Necessity follows by integrating squares. Sufficiency follows from the positive-definite Fourier representation theorem and uniqueness of Fourier transforms of finite measures. One can always take c = 1 here. At that point the weight factor is one for every probability.

For five, the spectral representation and dominated convergence at large x give $0=1+\int\rho$. Therefore **every normalized mixture has continuum mass −1**. This is stronger than testing selected windows. No dilation of an absolutely continuous cut creates an isolated positive-mass atom, by Tonelli applied to its variation. Nor does a positive mixture of the minimal repair create a massive atom. A discrete BD mixing law instead retains its off-axis poles.

## Real-cut certificates for broad laws

[Code](mixture.py) · [Output](cuts.log) · [Inherited log series](locus385.py). On [.001,512] the 260-term shifted log series has error below $10^{-125}$ per component by the [parent majorant](../LAW-0386/locus385.py). The adaptive 13,938 cells enclose each density over the full cell. Below .001 the leading logarithm, geometric remainder and linear lower bound give $|\rho|<1$ and positive sign. The [rotated bound](../LAW-0386/anchor.py) gives $|K|>.33/\ell$ beyond 512. For the Fourier transform of the corresponding layer profile F, $|\rho|=|\widehat F(\sqrt s)|/(2\pi\ell |K|^2)$. With $J_m=\|\Delta^m F\|_2^2$ use the [exact rational recurrence and Plancherel estimate](../LAW-0386/spectrum.md) for each list with m = 20. The integral of $s^a|\rho|$ above T = 512, a = .1, is bounded by

$$\frac{2\sqrt{J_m}}{\ell}\frac{T^{a-m}}{\sqrt{2m-2a}}\left(\frac{\ell}{.33}\right)^2.$$

The respective bounds are $1.10\times10^{-7}$ and $6.81\times10^{-6}$. Direct real-cut masses are inside [.7737,.8070] and [−1.080,−.9216]. For BD the complex pair explains why the first is not −1.

For $y=\log u$ with density p, $s\rho_P(s)=\int \rho(t)p(\log t-\log s)\,dt$. Two exploratory examples distinguish the jump from a physical spectrum.

* **Symmetric.** Take $p(y)=\epsilon e^{-\epsilon|y|}/2$, $\epsilon=.005$. Dividing by $p(-\log s)$ leaves the mass up to error at most $\int|\rho(t)|[\exp(\epsilon|\log t|)-1]\,dt$. The enclosures give .0721 and .1394 as upper bounds. Thus BD has a strictly positive ordinary cut everywhere and five a strictly negative one. This law has infinite mean u and needs prior contact removal.
* **Finite mean.** Use $p(y)=ab/(a+b)$ times $e^{ay}$ below zero and $e^{-by}$ above, a = .1 and b = 2. Its mean u is $ab/(a+b)[1/(a+1)+1/(b-1)]$. For BD the sign equals that of $R(s)=\int_0^s t^a\rho(t)dt+s^{a+b}\int_s^\infty t^{-b}\rho(t)dt$. Below 8 the direct density is positive. R is concave in $s^{a+b}$ there since its derivative is the second integral. Its limit at zero is zero. On [8,512] prefix and suffix lower bounds include the worst negative contribution from the current cell, with the tail allowance above. They give R > .382. Farther out the whole possible negative tail costs at most its absolute weighted integral, leaving R > .867. This is a proper finite-contact mixture with an everywhere positive BD real cut. The pole and Euclidean tests still fail.

## What thinning actually implements

For one global retention fraction r, Poisson thinning changes the density by r. If the operator scale follows the retained spacing then $u=r^{-1/2}$ relative to that original spacing. The normalized source convention is essential. A log-uniform distribution of u on [1,U] corresponds to density $1/(2r\log U)$ on $[U^{-2},1]$. Uniform retention gives $2u^{-3}$ on $u\ge1$. Fixed physical smoothing with compensating weights instead preserves the scale. The [0341 disjoint-interval identity](../LAW-0341/pole.md) holds conditionally at fixed resolution. It does not select a distribution and does not factorize products of several chains sharing the same draw. Neither broad two-sided example is thinning of one fixed finite-density parent since both require u below one.

A scale-free density proportional to $1/u$ on the entire positive axis has no probability normalization. For a log band expanding symmetrically to infinity, the separated response tends to half the local massless pole at fixed positive x by the two endpoint limits of f. Moving only the upper boundary to infinity gives zero. The limits lose infrared normalization and depend on the cutoff procedure. No new positive continuum or physical choice of L follows.

**A direct retention test.** For uniform r the ordinary cut is $2s\int_s^\infty \rho(t)t^{-2}dt$. At s = 15 [Arb](retention.py) gives [−.01095,−.00935] for BD and [−.16017,−.14289] for five. The same distribution gives a projected one-loop Im between −5.670 and −3.375 times 10⁻²⁰ for five in the independently mixed field. [Exact run](retention.log). For log-uniform [1,4], the positive BD interval around 15 conceals a negative interval at 6. The direct log-band integral at 6 lies in [−.0880,−.0870] for BD and [−.2355,−.2278] for five.
