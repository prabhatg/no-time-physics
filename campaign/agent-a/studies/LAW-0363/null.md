# What a direct link measures on an expanding background

[Design](nullplan.md) · [Finite-separation quadrature](null.py) · [Numbers](null.log)

**Independent challenge.** I was given the proposed link-to-conformal amplitude ratio and the conjecture of failure in radiation. I used the boosted rest diamond to check both, with no primary scores or code. The amplification depends on the intervening expansion. A test with four events cancels separate source and receiver gains under a stated factorization assumption.

## Derivation without a prescribed scalar curvature coupling

Fix a spatially flat 3+1 metric $a(\eta)^2(-d\eta^2+d\mathbf x^2)$ on a finite patch containing the diamonds, with smooth strictly positive a. Let the endpoints differ by $T>0$ in conformal time and by $r\le T$ in coordinate distance. Define $s=1-r^2/T^2$, $\beta=r/T$. A causal diamond in conformal coordinates has the ordinary Minkowski shape. Rescale a unit rest diamond by $T\sqrt s$ and boost by β. In rest coordinates $0<u<1$, $|z|<b(u)=\min(u,1-u)$, with z axial, the lab time is $\eta_0+T(u+\beta z)$. The transverse disk has area $\pi[b(u)^2-z^2]$. The boost preserves coordinate volume. Thus
$$
 V=\frac{\pi T^4s^2}{24}W(\beta),\qquad
 W(\beta)=24\int_0^1du\int_{-b}^b dz\,(b^2-z^2)a(\eta_0+T(u+\beta z))^4 .
$$
At β=1 put $v=u+z$. For given $0<v<1$, u ranges from $v/2$ to $(1+v)/2$. The transverse weight rises linearly from zero to $v(1-v)$ at $u=1/2$, then falls linearly to zero. Its integral is $v(1-v)/4$. Hence
$$
 W(1)=6\int_0^1 v(1-v)a(\eta_0+Tv)^4dv .
$$
With a homogeneous Poisson process in physical volume and fixed test endpoints, the mean direct-link indicator is $e^{-\rho V}$ in the cone. For the conventional multiplier $\sqrt{\rho}/(2\pi\sqrt6)$, the substitution $y=\sqrt{\pi\rho T^4/24}\,s$ gives a one-sided Gaussian weak limit. The positive minimum of a dominates the integrand by an integrable Gaussian at fixed T. Compare with the retarded conformal scalar Green function $\delta(T^2-r^2)/(2\pi a_0a_1)$ for T positive, against the same smooth probe. The ratio of coefficients of the null distribution is
$$
 H_{01}=\frac{a_0a_1}{\sqrt{W(1)}}.
$$
The integral concerns neighboring timelike pairs. Evaluating an exactly null pair would instead give zero interval volume for any history. A conditional endpoint density or trigger depending on the interior would also require a different sampling argument.

## Which histories work?

For reciprocal-affine a, put $w=1/a$. Replacing w by its chord $w_0+(w_1-w_0)v$ gives $W(1)=1/(w_0w_1)^2$ by integration, so $H=1$. Convex w lies below this chord, whence $H\le1$, with strict inequality for a nonaffine chord segment. Concave w reverses the inequality. A short-interval expansion gives
$$
 H=1-\frac{T^2}{5}\frac{w''}{w}+O(T^3)
   =1-\frac{T^2}{10}R_{\mu\nu}n^\mu n^\nu+O(T^3)
$$
at the initial endpoint for $n=(1,\hat{\mathbf r})$ in conformal coordinates. Thus matching every interval forces reciprocal-affine a in this family. The coefficient also follows by comparing the $-1/60$ link term of [Nomaan X, Dowker and Surya, Eq. 64](https://arxiv.org/pdf/1701.07212) with the $+1/12$ Van Vleck term. The small-interval difference is consequently implicit in existing theory.

In radiation $a=1+\eta$ the scalar curvature $6a''/a^3$ vanishes but the null Ricci contraction is positive. No change of a regular scalar potential $m^2+\xi R$ repairs the direct coefficient. After conformal rescaling such a term becomes a regular potential in a flat wave equation. The transport equation multiplying the derivative of the null delta is unchanged. Only the tail is affected, as in the [Hadamard construction, §14.2](https://doi.org/10.12942/lrr-2011-7). A different principal part, singular light-cone correction, a first-derivative interaction or a nonlocal detector is a different hypothesis.

## Checking the finite response

The evaluator integrates the retarded mean on a spatial slice with constant radial weight. The measure $r^2dr$ gives the extra factor β below. Dividing by the conformal response and writing $N=\pi\rho T^4/24$ gives
$$
 H_N=\frac{2a_0 a_1}{\sqrt{\pi}}\int_0^{\sqrt N}
 \beta\,e^{-y^2 W(\beta)}dy,\qquad \beta=\sqrt{1-y/\sqrt N}.
$$
Here the dimensionless N scales with density. It is not the number of trials. Profiles have $a\ge1$ on the tested interval, so truncation above y=9 costs at most $a_0a_1\,\mathrm{erfc}(9)$. Gauss–Legendre orders 24 and 48 initially differed by up to $1.60\,10^{-5}$, failing the refinement target. Orders 48 and 72 agree within $10^{-7}$. This is numerical convergence, without an interval error certificate. The exact radiation fractions use polynomial integration.

|Profile on the unit interval|Limit|N = 100|N = 1,000,000|
|---|---:|---:|---:|
|Constant|1|.971127|.999718|
|Reciprocal-affine|1|.990297|.999906|
|Radiation|.834576|.826187|.834494|
|Distorted|.789912|.782226|.789836|

The distorted history adds $8[u(1-u)]^2(2u-1)$ to radiation. It has the same endpoint scale factors and slopes, redshift, conformal span, comoving separation and integrated proper duration 3/2. The first half proper duration is 7/12 instead of 5/8. A midpoint coincidence record with an independent clock separates the histories. Their common end-to-end calibration alone cannot determine the link response. No Friedmann equation or matter content is inferred for the distortion.

## From amplitude to a falsifier

Use collinear null markers at conformal times 0, 1/2, 1 in the radiation example. Compare *independent* repeated impulse and response measurements after removing known geometrical dilution and the conformal reference. It would be incorrect to multiply link indicators on a single null line or to demand semigroup composition of a Green function without the appropriate surface integral. The three measured coefficients instead test whether a ratio of endpoint factors can reproduce them. Exact integration gives
$$
 H_{02}^2=140/201,\qquad
 C=\frac{H_{02}}{H_{01}H_{12}}=\sqrt{7710973/9117360}=.91964463\ldots .
$$
A conformal response or arbitrary factor $f_j/f_i$ multiplying it has $C=1$. A local exponential absorption coefficient integrated along a fixed ray also factorizes. With relative amplitude errors of magnitude at most e in each leg, the two C ranges are disjoint for $C[(1+e)/(1-e)]^3<1$, or e below .01396. A receiver and a source with independent gains at the middle station can counterfeit this test.

**Exploratory four-event correction.** At times 0, 1/3, 2/3, 1 let $Y_{ij}=A_i B_j H_{ij}$ with arbitrary fixed launch and reception gains. Then
$$
 \frac{Y_{02}Y_{13}}{Y_{03}Y_{12}}
 =\sqrt{47426553/44182256}=1.03606460\ldots
$$
where any purely factorized rival yields 1. The same worst-case envelope test gives disjoint ranges below .4428% residual relative error per arm. Use a common conformal carrier profile, matched spectral response and independently measured distances. Time or frequency dependent joint gains, coherent reflections or a path filter with transmission H itself still reproduce the data. Scanning pulse shape and measuring the interior tail would test some of those alternatives. Arbitrary path response remains unidentified.

These are normalized ensemble means of signed linear amplitudes with all starts, including zeros. A quadratic counter alone would need a separate conversion. Counting noise, fluctuations on a single order, pulse energy, geometric calibration and the availability of separated control pulses remain experimental requirements. Time and distance in the derivation come from the supplied conformal metric. Relative clock and propagation records require calibrated periods, geometry and null speed. A fundamental metric with identical records remains viable.

## Literature boundary

[Surya's review](https://doi.org/10.1007/s41114-019-0023-1) explicitly identified extension to flat FRW as a question. The earlier four-dimensional de Sitter calculation is recovered here. [August 2026](https://arxiv.org/abs/2608.18753) and [October 2026](https://arxiv.org/abs/2610.26221) studies concern other dimensions and constructions in constant curvature. My targeted search found no prior measurement of this four-event prediction. It cannot establish priority for the general integral or test.
