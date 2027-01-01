# How much scatter must pay for a shift in the mean?

[Finite-sample stellar test](stellar.md) · [Proof kernel](Work.lean) · [Numbers](counts.log) · [Model](mechanism.md)

This extension was derived after the pinned six-mode test. It does not spend new discovery credit. It gives a necessary population condition for a broad class of flux redistribution models. The finite-sample bound in the stellar note uses the more specific gamma density.

## A bound independent of the number of modes

Let G be strictly positive with mean one, finite third moment and square-integrable logarithm. Write $u=G-1$, $v=\mathbb E u^2$, $Y=\ln G-\mathbb E\ln G$, $B=-\mathbb E\ln G$ and $V=\mathbb E Y^2$. Assume

$$
\mathbb E u^3\le 2v .
$$

This is a restriction on the bright tail. It holds for **any** $G=w_0+\sum_j w_j E_j$ with nonnegative weights summing to one and independent exponential powers of mean one. The variance is $\sum_j w_j^2$, the third central moment $2\sum_j w_j^3$. A fixed covariance among zero-mean proper complex Gaussian amplitudes can be diagonalized before summing their powers, so arbitrary fixed eigenvalues are allowed. The result also survives mixtures of conditional laws that each have mean one and satisfy the same third-moment restriction. Mixtures of different means require a fresh check.

For $F=G\ln G-G+1$, Taylor integration and convexity of the reciprocal give

$$
F=u^2\int_0^1\frac{1-t}{1+tu}\,dt
\ \ge\ \frac{3u^2}{2(3+u)}
\ \ge\ \frac{21}{50}u^2-\frac{3}{50}u^3 .
$$

The first bound uses probability density $2(1-t)$ of mean $1/3$. For the second, multiplying the difference by $3+u$ gives $3u^2(u-2)^2/50$. Taking expectations yields $\mathbb E F\ge3v/10$. Meanwhile $uY\le3u^2/10+5Y^2/6$ by a square. Since $\mathbb E(uY-F)=B$,

$$
0\le B\le \frac56 V,\qquad
\ln(H_{\log}/H_*)=\frac{B_a-B_f}{2}\le\frac5{12} V_a.
$$

Only mean one and a finite log mean are needed on the far side. The constant need not be optimal. For an ideal complete log-candle ladder the near population must therefore have an extra magnitude SD of at least

$$
\frac{2.5}{\ln10}\sqrt{\frac{12}{5}\ln(72.30/69.52)}
=\mathbf{0.33306\ mag}.
$$

In the equal-gamma case the [stronger lower bound](stellar.md) is .42998 mag. If .086 mag were the true total population SD and independent astrophysical variation could only add variance, the broader class could raise the rate by at most **.262%**. An observed sample SD is not an upper confidence limit on the population SD. No unrestricted p-value follows from this last substitution. Selection, luminosity–gain covariance, nonlinear standardization or a host-common field alter the inference.

**Scope of the formal proof.** The Lean declaration L513.scatter sums the pointwise inequalities over arbitrary finite nonnegative weights given the rational entropy bound and moment constraint. The integral argument above, the interpretation as log gains, the extension by expectation and the empirical transfer are analytical steps outside Lean. No claim of mathematical priority is made.

## Why a tail assumption is essential

Let $p=10^{-5}$. Choose a common gain $g=.924493391\ldots$ and rare gain $h=[1-(1-p)g]/p=7551.585\ldots$ so that $(1-p)\ln g+p\ln h=-2\ln(72.30/69.52)$. [The script](counts.py) solves that monotone equation on the low-gain branch. The mean power is one, the full target shift occurs and the log-based magnitude SD is only **.03093 mag**. This is a deliberately fitted mathematical counterexample. It violates the moment condition and would predict an extreme bright tail. It is not a proposed fit to the sky.

More generally as p goes to zero the ordinary gain approaches the inverse square of the target ratio while the magnitude variance decays as $p\ln^2 p$. Thus flux conservation alone gives no positive lower bound on log scatter at fixed bias. A catalog truncated at both brightness limits cannot settle that possibility by its fitted dispersion alone. One needs an independently selected parent catalog, calibrated missing counts and a check on total intensity. For a mechanism coherent across an entire host, one instead needs many independently calibrated hosts.
