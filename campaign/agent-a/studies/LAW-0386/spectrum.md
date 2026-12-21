# What the light cone has to carry

## Decision and scope

For an ordinary real finite Poisson layer rule the sign problem was settled by [LAW-0303](../LAW-0303/inversion.md). LAW-0385 should have cited that theorem and the [LAW-0278](../LAW-0278/README.md) ultraviolet obstruction. The contribution of [0385](../LAW-0385/selection.md) was the minimum stable **finite** degree, its region and the explicit witness. This study tests three precise enlargements. A local expansion through a square root does not specify a kernel at all separations.

|Addition to a nonzero finite list|Stable, normalized and particle positive together?|
|---|---|
|Any multiple of the exact compact spectral inverse of 0303|No. Its jump ends while the finite term keeps changing sign.|
|Cone and an exponential in volume times a finite polynomial in its square root|No for any nonzero interior, even after tuning the infrared conditions.|
|A full retarded tail obtained by filling the negative part of the inverse equation spectrum|**Yes** for every repair strength κ≥1 with the normalization below.|

Here stability refers to the flat infinite-volume mean on the physical sheet. Positive spectral measure refers to the propagator with its local contact separated. The completion is an additional postulate. Its exact spectral statement concerns a distributional continuum rule.

## Why the truncated correction fails

Write $x=c\tau^4,\ c=\pi/24$, with lengths in nonlocal units L. A genuine retarded light cone contributes a real multiple of $1/z$ off the origin. It has no ordinary jump at any positive squared mass. The unwindowed interior $\sqrt x$ gives a $z^{-3}$ term by scaling the radial transform and violates the infrared equation if left uncanceled. The specific 0303 target has spectral support in $[0,U]$ and one isolated atom in the inverse equation. A nonzero remaining finite component therefore retains both signs arbitrarily far out.

A stronger obstruction covers **all** real finite polynomials R with interior $F(y)=e^{-c|y|^4}R(|y|^2)$ on Euclidean four-space. As in 0303 the cut of the radial retarded transform is proportional to the ordinary Fourier transform $\widehat F(\sqrt s)$ by the boundary value of $K_1$. A local real polynomial and the cone do not affect that sign test. F is Schwartz and its Fourier transform is radial, real, entire along lines and nonzero if R is nonzero. If one sign prevailed outside a ball, the moments $\int k_1^{2n}\widehat F(k)\,d^4k$ would eventually have that strict sign. A shell with $|k_1|$ beyond the ball exists by analyticity and dominates the absolute contribution from within it. But these moments divided by $(2\pi)^4(2n)!$ are the even Taylor coefficients of the entire function $F(iy,0,0,0)$. An infinite tail of coefficients of one strict sign would make that function diverge on the positive real y axis. Instead $e^{-cy^4}R(-y^2)$ tends to zero. This contradiction proves recurrent signs. It also explains why **a cusp alone does not fix the problem**. If the entire interior is canceled, the isolated $1/z$ in the equation must also vanish to preserve the infrared slope. A purely local free equation is outside the claimed nonzero finite-list result.

## A constructive addition retaining the six coefficients

Put $z=L^2(\mathbf k^2+p^2)$ for Laplace frequency p. For the [0385 witness](../LAW-0385/selection.md) let
$$ K(z)=(d+.02Dd+.03D^2d)/\ell,\quad D=z\partial_z,\quad \ell=1.05\sqrt6/4 .$$
K is diagonal minus retarded integral, so the sign in 0303 is $B=-K$. Its slope is one. The list is $(1.08,-12.92,41.68,-66.96,56.32,-19.2)$. [Lean](Work.lean) verifies the exact moment factorization for the full a,b family and its three cancellations. [Anchor check](anchor.log) replays the argument-principle bank inequalities. [Z3](gates.log) checks the finite algebraic implications.

Define $M(s)=\Im K(-s+i0)/\pi$, $h=M/s$. The jump is signed, with $h(s)=Cs+O(s^2)$ near zero and $C=1.16/(2(4\sqrt c)^2\ell)=.43068966\ldots$. The factor 1.16 comes from acting on the logarithm's quadratic coefficient. The radial Fourier relation gives rapid decay at infinity. A slit contour for $K-1/\ell$, using the [0385 rotated outer and small-circle bounds](../LAW-0385/selection.md), gives
$$ K(z)=1/\ell-\int_0^\infty\frac{M(s)}{z+s}ds
       =\int_0^\infty\frac{z}{z+s}h(s)ds,\qquad
 \int h=1/\ell,\quad\int h/s=1 .$$
These identities use the value and slope at zero. Zeros of K are immaterial to this dispersion relation for K itself. The [bank checks](anchor.py) give opposite signs already at 1 and 15.

Let $h_-=\max(-h,0)$ and $A=\int h_-/s$. Add to the **equation** the response from those modes, with no fitted mass threshold:
$$\boxed{K_\kappa(z)=
 \frac{K(z)+\kappa\int_0^\infty z h_-(s)/(z+s)\,ds}{1+\kappa A}},
 \qquad G_{\kappa,\mu}(z)=\frac1{K_\kappa(z)+\mu},\quad \mu\ge0.$$
Use κ≥0. For κ=1 the addition is pointwise minimal in the class of nonnegative additive densities before normalization. κ=2 reflects the negative portion. The prescription retains the positive part of the original equation spectrum. It does not preserve all original predictions.

**Exact threshold.** For κ<1 a negative open interval remains. Wherever the jump is strictly negative the inverse particle density is negative, for every real additive mass shift. For κ≥1, $\tilde h=(h+\kappa h_-)/(1+\kappa A)\ge0$ and $\int\tilde h/s=1$. On positive z the equation is positive. For nonreal z,
$$\frac{\Im K_\kappa(z)}{\Im z}=\int_0^\infty \frac{s\tilde h(s)}{|z+s|^2}ds>0.$$
Thus no growing mode exists anywhere off the cut, including after a nonnegative additive mass. This sign proof is global. Sampling the cut would not suffice. K is now a complete Bernstein function and its shifted reciprocal is Stieltjes by [Schilling, Song and Vondraček, Bernstein Functions, Theorem 7.3](https://doi.org/10.1515/9783110269338). Equivalently the reciprocal is positive on the positive axis, analytic off the cut and maps the upper half-plane into the lower. The massless pole has unit residue. For $\mu>0$ the pole disappears. A massive term in the equation need not create a particle of sharp mass.

## Excluding hidden poles for the minimal completion

The Stieltjes property permits neutral atoms. For this anchor at κ=1 there are none at strictly positive s, for **any** $\mu\ge0$. At $M>0$ the imaginary part is nonzero. Otherwise [Arb](gaps.py) shows that $s>8$ and that the positive part $M_+$ grows at rate at most .04 for all subsequent arguments. For $0<s\le.001$ use the first log coefficient and the geometric bound in [anchor.py](anchor.py). Enclose [.001,8] and [8,512] by 14 and 42 intervals. Farther out use the rotated integral of 0385 with $w=\sqrt{zy}\cosh v$. The extra third dilation multiplies the base integrand by $1-19w/8+9w^2/8-w^3/8$. Each absolute power j costs $(6)_j/\sin^j(\pi/8)$. This gives $|M'|<.001299$ there. Bounds on the derivative where M is positive also bound upward slopes of its positive part.

At a zero of $M_+$ the negative contribution to $(1+A)\Re K_1(-s)$ is at most
$$ \int_s^\infty\frac{M_+(t)}{t-s}dt
 \le .04(18)+13.035/18 < 1.445 < 1/\ell+\int h_-.$$
Here $\int M_+=\int s h_-$ since $\int M=0$. Contributions below s have the favorable sign. Thus the real part there is positive. The locally Lipschitz density has continuous Cauchy boundary values on compact positive subintervals (subtract the value at the singular point). With the denominator separated from zero there, Stieltjes inversion gives just the continuous density
$$\rho_{\kappa,\mu}(s)=\frac{s\tilde h(s)}{|K_\kappa(-s+i0)+\mu|^2}$$
for κ=1, plus the stated origin pole when $\mu=0$. The assumption of a positive sharp massive particle is falsified for this realization.

## Why this really adds a cone and a square root

Write $d\nu=s\tilde h(s)ds$, $P_j=\int s^j d\nu$, $D_\infty=\int\tilde h$. In the sign convention B, the contact is $-D_\infty$. The off-contact kernel is the sum of retarded massive Green functions with measure ν. Using [0303 inversion](../LAW-0303/inversion.md),
$$ B_{\rm off}=\frac{P_0}{2\pi}\theta(t)\delta(\tau^2)
 -\theta(t)\theta(\tau^2)\int\frac{\sqrt s J_1(\sqrt s\,\tau)}{4\pi\tau}d\nu(s).$$
Inside the cone the expansion is $-P_1/(8\pi)+P_2\sqrt{x/c}/(64\pi)+O(x)$. For the original signed kernel $P_0=P_2=0$ by the vanishing odd Laplacian moments of the quartic profile, and $P_1=-8\pi(1.08)/\ell$ from the constant at the origin. These moments become finite and positive after clipping. The complete Bessel integral is essential.

|κ|Contact magnitude|Cone weight|Interior constant|Coefficient of √x|Propagator continuum weight, including any massive atoms|
|---:|---:|---:|---:|---:|---:|
|1|2.149303|12.468317|−13.727869|309.601701|1.699060|
|2|2.693926|23.898813|−27.852917|593.433180|2.293102|

### Enclosure details

[Moment code](moments.py) · [Full intervals](moments.log). The 0385 log-polynomial coefficients $D_n$ in z give $h/s=\sum_{n\ge2}D_n(-1)^n(1+.02n+.03n^2)s^{n-2}/\ell$. To 1024 use $1024/(4\sqrt c)<708$. For the omitted log coefficients the [same two-parity majorant](locus385.py) at 708 gives less than $10^{-58}$ before division by $\ell\,1024^2$ for this polynomial. The negative part is 1-Lipschitz. Integrate the polynomial exactly on separated cells and enclose unresolved cells through bisection depth 36.

For a rigorous infinite tail put $F(y)=e^{-x}P(x)$ using the original list with factorial denominators, $x=c|y|^4$. Then $|h|=|\widehat F(\sqrt s)|/(2\pi\ell s)$. Write $\Delta^mF=|y|^{-2m}e^{-x}Q_m(x)$, with $Q_0=P$ and $Q_{m+1}=(4E-2m+2)(4E-2m)Q_m$ for $E=x(\partial_x-1)$. In four dimensions
$$ J_m=\|\Delta^m F\|_2^2=\tfrac{\pi^2}2c^{m-1}\sum_i [x^i]Q_m^2 (i-m)!/2^{i-m+1} .$$
Only $i\ge m$ occur. Compute the sum with exact fractions. Plancherel gives $\int s^{2m+1}|\widehat F|^2ds=16\pi^2J_m$. Cauchy–Schwarz bounds the absolute j moment beyond T by
$$ \frac{2\sqrt{J_m}}{\ell}\frac{T^{j-m-1}}{\sqrt{2m+2-2j}} .$$
Use m=24, T=1024. In order $j=-1,0,1,2,3$ the negative-part moments are .04539705, .69164329, 13.03434216, 402.89603623 and 23544.19086. The last tail bound is below $2.6\times10^{-7}$. [Static consequences](force.md).

## From a continuum design to records

There is a route to **mean** approximation. In units L, retain the old smeared weights at base density 1. Add the cone with $\sqrt r/(2\pi\sqrt6)$ times the empty-interval indicator at sampling density r, multiplied by the added cone weight. Its mean tends distributionally on flat compact tests to the retarded light cone by the one-sided Gaussian integral in $\tau^2$. For the added interior Bessel integral use the interval estimator $x=n/r$, where $n\sim\mathrm{Poisson}(rx)$ in the test host. The Bessel tail is bounded and continuous by its finite first moment and $|2J_1(v)/v|\le1$. Hence the plug-in **mean** converges by concentration and dominated convergence. Add the prescribed local contact and infrared normalization. At fixed r this is neither an exact cone nor a certificate for the particle spectrum of a finite random inverse. A curved start, gauge interaction and a nonlinear state limit require additional tests.

For inherited unitary link transport, every scalar edge transforms by endpoint conjugation. Products, inverses and positive parts preserve that covariance. The scalar Fourier proof used translation invariance and supplies no positivity theorem in an arbitrary gauge field. Selection by the fewest stable finite layers loses force once a different spectral modification may be designed for each list. The same clipping construction applies to the original BD list at the equation level. No unique fundamental layer law follows.
