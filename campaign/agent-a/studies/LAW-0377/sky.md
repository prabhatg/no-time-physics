# A six-redshift test of the probability law

[Original screen](../LAW-0331/cosmology.md) · [Frozen extension](bridgeplan.md) · [Data](bao.dat) · [Primary intervals](census.log) · [Post-review calculation](rivals.py) · [Intervals](rivals.log)

**Question.** Given today's endpoint, what fraction of histories have positive squared expansion at six redshifts and can place all six true radial ratios inside the published central values ±3 quoted standard errors, allowing one common sound ruler? Every generated history is in the denominator, including failures. This is a diagnostic of the assumed ensemble. It assigns no measurement errors to simulated histories, uses no transverse data or joint survey covariance, and provides neither a p-value nor a likelihood for the original dynamical cosmology.

Use the six $D_H/r_d$ rows of [DESI DR2 II, Table 4](https://arxiv.org/html/2503.14738v2) in increasing redshift. The [data](bao.dat) also preserve the unused transverse columns. As in LAW-0331 condition on the present density, with reference flat matter fraction .30, no radiation and no feedback in the volume. LAW-0350's local diamond counts are a distinct observable. They supply no global past light cone or present density.

For scale factor $a_{\rm FLRW}=x^2$ let $f(x)=2/\sqrt{.3+.7x^6}$ and $x_z=(1+z)^{-1/2}$. The reference past four-volume is

$$
H_0^4 V(z)=\frac{4\pi}{3}\int_0^{x_z}x^8 f(x)\left[\int_x^{x_z}f(y)dy\right]^3dx .
$$

Monotone factors bound each integrand separately at cell ends. [Arb](census.py) sums both envelopes on 8192 cells including zero. This yields $H_0^4V_0=0.129\pm0.000444$ (outward enclosure). Define $A=a/(3H_0^2\sqrt{V_0})$, where a is the [geometric amplitude](census.md). Here $A/a$ is about .93. The earlier linearized .07031 critical fraction corresponds to roughly .0758 in geometric units and depends on the prior. We do not extrapolate that linearization to huge A.

## Direct bound with an unknown ruler

Let $q_i=V_0/V_i-1$, $b_i=.3(1+z_i)^3+.7$ and $E_i^2=b_i+A B(q_i)$ with standard Brownian B. This follows for a Gaussian integrated action with covariance proportional to the smaller volume, after division by V and conditioning on its value today. The conditional covariance in critical units is $A^2\min(q_i,q_j)$. This particular time change gives independent Gaussian increments in q. A varying vacuum with independently conserved dust would violate the Bianchi identity if it had only vacuum pressure. One must supply an exchange or additional effective stress and account for perturbations. This reference process does neither.

Write $[l_i,h_i]$ for the radial boxes. The common prediction is $k/E_i$, $k=c_{\rm light}/(H_0r_d)>0$. For fixed first value $W=E_1^2/A>0$, later values $E_i^2/A$ must lie between $W(l_1/h_i)^2$ and $W(h_1/l_i)^2$. This projection enlarges the acceptance region because the optimal common k may differ across pairs. Conditional on every past reading, the next density is at most $1/\sqrt{2\pi\Delta q_i}$. If $d_i$ is this ceiling times the difference of the two ratio squares, iterated conditioning gives

$$
P(\mathrm{pass}\mid\mathrm{today})\le \left(\prod_{i=2}^6d_i\right)
\mathbb E[(b_1/A+\sqrt{q_1}Z)_+^5],\quad Z\sim{\cal N}(0,1).
$$

The original calculation replaced Z by its absolute value. The result is **below .0014** for both unit-mark SM rows. The first node alone fails positivity with probability near .50. At a=.02 the raw bound exceeds one and is vacuous. The test does not show that a small amplitude fits.

## Review changed the interpretation

An independent reviewer integrated in redshift and obtained $H_0^4V_0\simeq .12920742$, $\prod d_i\simeq3.24499\,10^{-6}$ and the original ceilings .001290 and .001298. A sharper post-score bound uses $Z_+$ in place of $|Z|$, giving **below .0007** in both cases. For independent standardized innovations whose CDFs differ from Gaussian by at most ε, replace each factor by $d_i W_++2\epsilon$. Clip the product to one before integrating over the first innovation. It is bounded and monotone so changing the first CDF costs at most ε by integration over level sets. Removing the clip and integrating the polynomial against the positive-part bound gives [ceilings](rivals.log) below .011 at ε=.01. This controls an explicitly nearby class.

**Rival.** In q replace B by a compound Poisson process of rate λ=.0001 with independent equiprobable jumps $\pm1/\sqrt\lambda$. It has exactly the same centered covariance, independent increments and endpoint at q=0. No jump through $q_6$ occurs with probability $e^{-\lambda q_6}>.95$. In this case $k=29.5$ passes all six boxes. At the last node the standardized excess kurtosis is $1/(\lambda q_6)\approx20.4$, versus zero for the Gaussian. This added rate and rare tail evade the Gaussian conclusion at fixed covariance. The rival lives in the **conditioned q process**. It has no demonstrated microscopic independent action per event in physical volume, no explanation of the endpoint, and no model of the dynamics through a jump. It does not rescue the fixed census amplitude comparison.

A future test needs a forward model for redshift windows, ruler calibration, stress transfer, and cross-direction covariance. Independent increments in angular patches cannot be assumed for one observer's nested cones. If realizations can be justified, compare the distribution of standardized increments, including tails, before fitting their variance. Six correlated survey points alone cannot measure this ensemble kurtosis.
