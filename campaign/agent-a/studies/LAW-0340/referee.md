# Independent mathematical audit of the four-dimensional symbol

This is an analytical audit of [the proposed family](family.md). The earlier clock calculation is independent of this symbol argument. The main adversarial question is whether approximation can create a hidden zero near a lip of the branch cut, particularly when a positive mass shifts the dangerous region close to a timelike argument. The final family argument and this check agree on the stronger all-mass statement. They use two more moment constraints than the original massless argument. I checked the normalization by a different transform and use a smaller tail weight in the approximation estimate below. It concerns the **mean symbol** on the closed physical sheet. It makes no claim of a positive particle spectrum, an explicit useful polynomial degree, stability on individual orders or stability after continuation to another sheet.

## Checking the transform independently

Let $x=s/2$ and take both boundary values of the principal slit. Use

$$
H_f(s)=4\pi\int_0^\infty \tau^2 f(\tau) K_1(\tau\sqrt s)\,\frac{d\tau}{\sqrt s},\qquad d_f=1-H_f.
$$

For $f_*(\tau)=(3/\pi)e^{-t}L_3(t)$, $t=\tau^2/2$, $L_3(t)=1-3t+3t^2/2-t^3/6$, the Mellin transform in s along the positive axis is absolutely interchangeable for $1<\operatorname{Re} p<2$. The Bessel factor has transform $2^{2p-2}\tau^{1-2p}\Gamma(p)\Gamma(p-1)$ by substituting $y=\tau\sqrt s$ and integrating the exponential representation of $K_1$. The remaining Laguerre integral is

$$
\int_0^\infty t^{1-p}e^{-t}L_3(t)\,dt
=\Gamma(2-p)(p-1)p(p+1)/6 .
$$

Together the transform is $2^p\Gamma(p)\Gamma(2-p)\Gamma(p+2)$. The beta integral gives exactly the same result for $\int_0^\infty a^3 e^{-a}/(a+s/2)^2\,da$. Mellin uniqueness and analytic continuation establish the proposed transform. On the cut take the analytic boundary limit. Substituting a negative real s directly in the ordinary double-pole integral would be invalid.

## A stronger target than absence of massless zeros

**There exist finite polynomials P for which the single fixed kernel** $f=e^{-\pi\tau^4/24}P(\tau^4)$ **has no zero of** $d_f(s)+m^2$ **at any nonzero physical-sheet s, simultaneously for all real** $m^2\ge0$. At zero $d_f(s)/s\to1$, so only the massless case has the required zero. Here mass means a nonnegative additive shift of this normalized dimensionless symbol.

First consider the Gaussian surrogate. Integrating by parts once gives

$$
d_*(s)=x\int_0^\infty\frac{a(3-a)e^{-a}}{a+x}\,da.
$$

On positive real x the original expression for H decreases strictly from one. Off the real axis,

$$
\frac{\operatorname{Im}d_*}{\operatorname{Im}x}=
\int_0^\infty \frac{a^2(3-a)e^{-a}}{|a+x|^2}\,da.
$$

If this vanishes, the same zero integral can be subtracted in the real part, giving

$$
\operatorname{Re}d_*=
\frac{|x|^2}{3}\int_0^\infty\frac{a(3-a)^2 e^{-a}}{|a+x|^2}\,da>0 .
$$

On the upper lip at $x=-y+i0$, $y>0$, the imaginary part is $\pi y^2(3-y)e^{-y}$. Its only zero there is y=3, where the cancellation in the first integral gives $d_*=3$. The lower lip is conjugate. Infinity is harmless since the large-argument Bessel bound below gives $H_*\to0$ uniformly.

Avoidance of zero alone would not control an arbitrary positive shift. A bound of order $|s|$ on the approximation error would also be insufficient to guarantee preservation of the distance to the whole negative ray near zero. In fact division of the polynomial in the first integral gives

$$
d_*=2x+x^2-x^2(3+x)e^x E_1(x)
=2x+x^2(1+3\gamma+3\log x)+O(|x|^3(1+|\log x|)).
$$

This expansion is uniform up to both lips by the logarithmic series for $E_1$. Write $x=r e^{i\theta}$ in the upper half-plane. For $0\le\theta\le7\pi/8$ the distance of $2x$ from the negative real ray is at least $2r\sin(\pi/8)$. In the remaining wedge the imaginary part through second order equals

$$
2r\sin\theta+r^2\left[(1+3\gamma+3\log r)\sin(2\theta)+3\theta\cos(2\theta)\right].
$$

For sufficiently small r the first two contributions are nonnegative and the last is at least $3r^2(7\pi/8)/\sqrt 2$. The remainder is $o(r^2)$. Reflection and compactness away from zero and infinity now yield a constant c>0 with

$$
\operatorname{dist}(d_*(s),(-\infty,0])\ge c\min(1,|s|^2).
$$

## Preserving that gap with finite layers

Use the norm $\|h\|_w=\int_0^\infty[\tau+\tau^7(1+|\log\tau|)]|h(\tau)|d\tau$. Impose exact equality of moments against

$$
\tau,\quad\tau^3,\quad\tau^3\log\tau,\quad
\tau^5,\quad\tau^5\log\tau,\quad
\tau^7,\quad\tau^7\log\tau .
$$

The last two are additional constraints for this extension. In particular $\int\tau^7 f_*\,d\tau=-144/\pi$ checks the sign of the $s^2\log s$ term. To prove approximation, substitute $u=\tau^4$ and approximate $e^{\pi u/24}f_*(u^{1/4})$ by polynomials in the finite measure $e^{-\pi u/24}w(u^{1/4})du/(4u^{3/4})$. The target is integrable in that measure. An annihilating bounded dual function gives an analytic Laplace transform in a neighborhood of zero with all moments zero. Analytic continuation to the imaginary axis and Fourier uniqueness force the dual function to vanish. Hence polynomials are dense in this weighted $L^1$. The seven continuous moment functionals are independent. Their images on the dense polynomial family span the entire seven-dimensional space, so seven fixed correcting polynomials remove the residual moment errors at vanishing extra norm cost.

Put $h=f-f_*$. When $|s|\le1$, subtract the logarithmic expansion of $K_1(z)$ through the $z^5$ terms, including the initial $1/z$, with $z=\tau\sqrt{s}$. All their integrals vanish by the exact moments. For $|z|\le1$ the remaining $O(|z|^7(1+|\log|z||))$ is bounded by a constant times $|z|^5$. For $|z|\ge1$ the original Bessel function is $O(|z|^{-1/2})$ uniformly in the closed right half-plane by its sectorial asymptotic. Thus the subtracted remainder is bounded by a constant times $|z|^5(1+\log_+\tau)$ in this range because $|z|\le\tau$. Multiplying by $\tau^2/|\sqrt s|$ gives the required $|s|^2$ bound. For $|s|\ge1$ instead use the **unsubtracted** estimate $|K_1(z)|\le C(|z|^{-1}+|z|^{-1/2})$ to obtain $|H_h(s)|\le C'\|h\|_w |s|^{-3/4}$. Consequently

$$
|d_f(s)-d_*(s)|\le C''\|h\|_w\min(1,|s|^2).
$$

Choose any finite approximation with $C''\|h\|_w<c/2$. The negative-ray gap survives. This proves the simultaneous assertion without prescribing any mass-dependent layer coefficients.

## A definite negative spectral interval

The sign obstruction is visible at fixed timelike arguments for sufficiently close members of this constructed family. Tighten the uniform error bound to be below $8\pi e^{-4}$ as well. On the upper lip the target obeys

$$
\operatorname{Im}d_*(-2+i0)=2\pi e^{-1},\qquad
\operatorname{Im}d_*(-8+i0)=-16\pi e^{-4}.
$$

Both signs persist in the approximating polynomial and on open intervals about those two points by continuity. In the Stieltjes convention the density of the contact-subtracted reciprocal at positive timelike variable t is

$$
-\frac1\pi\operatorname{Im}\frac1{d_f(-t+i0)+m^2}
=\frac{\operatorname{Im}d_f(-t+i0)}{\pi|d_f(-t+i0)+m^2|^2}.
$$

It is positive near t=2 and negative near t=8 for **all** nonnegative real mass shifts. The intervals can be chosen independently of the shift. This locates the violation for the sufficiently close approximants. The separate large-s obstruction in [the family analysis](family.md) covers arbitrary finite layers but does not prescribe where their sign failure occurs. The timelike variable is in the chosen symbol units. No experimental energy calibration follows.

## Scope of the audit

The extended argument preserves absence of roots, not the sign of the absorptive part on the whole cut. In fact the reference imaginary part changes sign at y=3. The existence argument gives neither a certified finite coefficient list nor a bound on its size or statistical cost. It does not repair a failed positivity test, prevent large amplification in a finite triangular inverse, or justify replacing a random inverse by the inverse of its mean.
