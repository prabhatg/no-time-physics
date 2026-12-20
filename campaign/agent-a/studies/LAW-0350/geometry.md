# Two ways to distinguish the same six means

**Scope.** These are two alternatives to an independent thermometer, answering [#741](https://github.com/prabhatg/no-time-physics/pull/741). This is a restricted model inversion. It does not need a theorem on reconstruction from *all* finite orders. Compare the [Myrheim–Meyer ordering fraction](https://doi.org/10.1007/s41114-019-0023-1), usually used to estimate dimension. Here dimension, interval selection and density law are supplied. Curvature is unknown. No priority claim.

## The two-point measurement

In a causal diamond O to Y sample n independent events uniformly in physical volume, conditional on n. Ignore any order labels. Count unordered comparable pairs and divide by $\binom n2$. One unlabeled event has only one order type. The two-point chain versus antichain is therefore the smallest induced-order test conditional on a fixed total, with no coordinates or interior marks. A single pair is informative but noisy. Marginal variance of the Poisson total adds no information at equal means.

Take +−−− in a stereographic chart with $ds^2=(dt^2-d\mathbf x^2)/(1-K\sigma)^2$, $\sigma=t^2-|\mathbf x|^2$, $K=H^2/4$. Write $y=\sigma(Y)$, $z=Ky\in[0,1)$ and
$$
 U(z)=2\sum_{j\ge0}z^j/(j+2),\quad A=24V/\pi=y^2U(z).
$$
By [LAW-0349](../LAW-0349/geometry.md), in the flat diamond $t=\sigma/y$ has density $f(t)=12[(1-t^2)/2+t\log t]$ on (0,1), with moments $12/[(n+1)(n+2)^2(n+3)]$. In the curved diamond multiply this density by $(1-zt)^{-4}/U(z)$. Conditional on the second point, its predecessor volume fraction is $t^2 U(zt)/U(z)$. Reverse the labels to count both orders. Hence
$$
 P(z)=\frac{2\int_0^1 f(t)t^2U(zt)(1-zt)^{-4}dt}{U(z)^2}.
$$

## Global monotonicity in the four-dimensional de Sitter family

Let numerator and denominator coefficients be $a_n,b_n$. All series before taking their ratio are nonnegative and absolutely convergent inside the disk. Use the moments above. With $m=n+4$ and harmonic numbers $H_j$,
$$
 a_n=\frac8m\left(H_{m+1}-H_3-\frac{m-2}{m+1}\right),\quad
 b_n=\frac8m(H_{m-2}-1).
$$
Indeed the first convolution is $4 E_f[t^{n+2}]\sum_{j=0}^n\binom{n-j+3}3/(j+2)$. Equivalently extract the coefficient of degree $n+2$ from $[-\log(1-z)-z](1-z)^{-4}$ by differentiating the binomial series with respect to the exponent. The denominator follows by partial fractions.

Drop the common positive factor $8/m$ within each ratio. The initial ratio is 1/10. The ratio of successive **increments** of the reduced numerator and denominator is
$$
 s_n=\frac{(n+2)(n+3)}{(n+5)(n+6)} .
$$
It begins at 1/5 and strictly increases. Thus every new running ratio strictly increases and remains below the next increment ratio. For $0\le x<y<1$ cross-multiply the two partial-series ratios. Each new degree n adds
$$
 \sum_{i<n}(a_nb_i-a_ib_n)(y^n x^i-x^n y^i)\ge0 .
$$
Degree one already contributes a strictly positive amount which survives the convergent limit. The coefficient ratios approach 1 and the denominator diverges as $z\uparrow1$, so P increases from .1 toward 1. This argument includes the flat endpoint. [Lean](Order.lean) proves the increasing increments, running-ratio implication, finite cross-difference and strict series comparison given convergence and positive denominators. The continuum reduction, exact coefficients, convergence and limiting endpoint use the mathematical argument here.

This determines **$H\tau=2\operatorname{atanh}\sqrt z$ without an absolute density**. With $\nu=\rho\pi/24$, the mean count divided by ν gives A. Then $y=\sqrt{A/U(z)}$, $K=z/y$, $\tau=\sqrt y\operatorname{atanh}(\sqrt z)/\sqrt z$ with the continuous flat limit. At fixed A this gives a global inversion. In a much less constrained model an unknown dimension or event intensity changes the answer. In particular at fixed chart coordinates a flat background and intensity $\rho(1-K\sigma)^{-4}$ reproduce the entire process. The same holds under a global rescaling of lengths and times with inverse fourth-power intensity change.

**Distance is a separate estimate.** Obtain the second marginal x and the common volume parameter l from [the overlap inverse](../LAW-0349/geometry.md) at the recovered K. The spacelike chord squared is $(x-l)(y-l)/[l(1-Kx)(1-Ky)]$. For a principal chord Q with $KQ<1$, length is $\arcsin\sqrt{KQ}/\sqrt K$. No length results from the one-interval statistic alone. The earlier global uniqueness question for two comparable roots using only six means remains open.

## Certified separation and measured efficiency

The legacy triples are (.01, 5.76, .0078073320020915394864511226) and (2.25, 2.25, .8050888174769319319637086594). [Arb](bounds.log) covers both full K brackets from [LAW-0349](../LAW-0349/bounds.log) using 80 coefficients and positive tail bounded by $4(.4)^{80}/.6$. At A=5.76 the two ordering probabilities are .10188902439 and .12219919816. The clocks read 1.558298 and 1.651700. The corresponding distances are 1.015136 and 1.187915 in calibration units.

|n|Lower K correct, Wilson 95%|Higher K correct, Wilson 95%|
|---:|---:|---:|
|64|330/512, 60.2–68.5%|322/512, 58.6–66.9%|
|256|400/512, 74.3–81.5%|399/512, 73.7–81.3%|
|1024|482/512, 91.8–95.9%|480/512, 91.3–95.5%|

The classifier sees only n and the comparable count. [Trials](order.csv) use the bracket midpoints, rejection sampling in the rest diamond and an independent integral of P. Each row is one independent preparation. No binomial independence across all pairs is assumed. For an analytic bound, randomly match disjoint pairs. Their indicators are independent. The full statistic is the conditional mean of that average over matchings. Jensen's inequality transfers the exponential-moment bound. At conditional n=141,558, near the earlier dose 24,576 times 5.76, the one-sided midpoint mistake bound is $\exp[-\lfloor n/2\rfloor(\Delta P)^2/2]<4.58\,10^{-7}$. This is a bound, not a simulated rate.

**Failures.** For joint reconstruction we supplied the dose n/5.76 and conditioned on exactly n in the big diamond. Its overlap with the small one was measured on these same events. Extra exclusive events were sampled with independent Poisson mean $(.01-C)n/5.76$. This tests the shape statistic at a fixed marginal, understating unconditional volume noise. The inverse reports missing for empirical P below .1 or above the numerical search ceiling P(.85), empty or saturated overlap, or nonprincipal length. At n=1,024 the lower branch loses 227 clocks, the higher loses two. Conditional relative RMS is 1.90% and 1.88%. Distances lose 449 and 404 readings. Only 12 and 18 of the respective 512 are within 15%. The flat control loses 267 of 512 clocks at n=256. Resolving two fixed candidates is much easier than estimating all unknowns. [All scores](order.log).

## An independent comparison using shared events

The order reviewer supplied [cross.py](cross.py), independently replayed here. Use time reversal of the same overlap formula with the two roots as spacelike tips and X or Y as their common upper event. Let the unknown squared chord between roots be r and write $X_i(r),Y_i(r)$ for these normalized common volumes in branch i. Each is strictly decreasing in r by monotonicity in l. This argument uses the algebraic chord, with no principal root-to-root geodesic required.

For the embedding use −++++ and norm-one points. The XY Gram has diagonal 1 and off-diagonal $g=1-2KQ$. Its plane is spacelike. The projected dot products for each root are $v_j=((1+Kx_j)/(1-Kx_j),(1+Ky_j)/(1-Ky_j))$. For matrix B of that plane the perpendicular root components have squared timelike magnitudes $c_j=v_j^TB^{-1}v_j-1$. They have the same past orientation since both roots precede X. Reverse Cauchy gives
$$
 r\ge [1-v_1^TB^{-1}v_2+\sqrt{c_1c_2}]/(2K)>1 .
$$
The lower bounds are near 1.22770 and 1.61450. The relative freedom includes boosts. Compactify at $t=1/r$ and divide the area by $t^2$ analytically. Outward-rounded subdivision into 1,024 boxes [certifies](cross.log) $X_2(5r/4)<.97 X_1(r)$ and $Y_2(5r/4)>1.03Y_1(r)$ for all finite $r\ge1$. Coarser grids were inconclusive. For $r_2\ge5r_1/4$ the X channel separates, otherwise Y does. These are also the covariances divided by ν for unconditioned common Poisson sampling. Absolute counts can become tiny at high rapidity, so no uniform finite-dose claim follows.
