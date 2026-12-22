# Independent audit of the conserved four-site transfer

This exploratory review received the signed source in the physical audit and the proposed Laplace reconstruction, with no access to the author's implementation. The transform and normalization hold. There is a distinction between truncating a Laplace integral and constructing a finite-duration experiment.

## Measure, gate and inversion

Use dimensionless angular frequency x=ωr/c, longitudinal wave number z, pole h=μr, and time τ=ct/r. Put $C(v)=\rho(\{h:h^2\le v\})$, where the measure includes scalar residues. Let $Q(z)=4\,\mathrm{sinc}^2(z)-\mathrm{sinc}^2(z/2)$ with unnormalized sinc. The angular average over the direction cosine u for a mode of momentum y=√(x²−h²) multiplies the one-site shell factor y by the squared trace filter. The substitution z=yu cancels y. Reflection removes the factor 1/2. Integrating over poles first gives exactly
$$
 P(x)=\int_0^x (x^2-z^2)^2 C(x^2-z^2)Q(z)^2 dz.
$$
For a dimensionless real envelope f(τ) and $g(x)=\int f(\tau)e^{-ix\tau}d\tau$, the phase variance is $(\omega_c t_P)^2\int_0^\infty P(x)|g(x)|^2dx/\pi$. If using dimensional Fourier transforms in seconds, multiply g by r/c. As a check, the Gaussian of width d in τ has $|g|^2=2\pi d^2 e^{-d^2x^2}$.

Set $J(p)=\int_0^\infty e^{-pz^2}Q(z)^2 dz$. It is finite and strictly positive. In the transform of P substitute v=x²−z² keeping z fixed, so dv=2x dx. This gives
$$
 H(p)=\frac{2\int_0^\infty x e^{-px^2}P(x)dx}{J(p)}
 =\int_0^\infty e^{-pv}v^2 C(v)dv=L''(p),\qquad
 L(p)=\int_0^\infty e^{-pv} C(v)dv.
$$
All integrands in the measure exchanges are nonnegative. Use $L(t)=\int_t^\infty(p-t)H(p)dp$, obtained by direct integration in p. Then $F(r)=\int (1+h)e^{-h}d\rho=\frac12\int_0^\infty e^{-\sqrt v}C(v)dv$, including a zero-mass atom by Tonelli. The heat integral for the exponential yields $F(r)=\int_0^\infty A(p) H(p)dp$ with
$$
 A(p)=\frac1{4\sqrt\pi}\int_0^p t^{-3/2}e^{-1/(4t)}(p-t)dt
 =\frac{1+2p}4\operatorname{erfc}(1/(2\sqrt p))-\frac{\sqrt p}{2\sqrt\pi}e^{-1/(4p)}.
$$
The positive integral avoids cancellation for small p.

## Uniform error for a Laplace interval

Suppose $F(r/2)\le U$. Then $C(v)\le Ue^{\sqrt v/2}/(1+\sqrt v/2)$. For small p use $\sqrt v/2\le3pv/4+1/(12p)$, so $H(p)\le128 U e^{1/(12p)}p^{-3}$. Dropping the subtracted t in the first expression for A gives $A(p)\le(p/2)\operatorname{erfc}(1/(2\sqrt p))\le (p/2)e^{-1/(4p)}$. Thus the missed integral below a is at most $384Ue^{-1/(6a)}$.

For large p use $y-\log(1+y)\le y^2/2$ at $y=\sqrt v/2$. Then $H(p)\le2U/(p-1/8)^3$ when p>1/8. Use $A(p)\le p/2$ to bound the missed integral above b by $U[(b-1/8)^{-1}+(b-1/8)^{-2}/16]$. At a=.005 and b=10⁶ the two bounds are respectively 1.282×10⁻¹² U and 1.000000188×10⁻⁶ U, rounded upward. For a pole h the independent reduced quadrature is
$$
 F_{a,b}(h)=\int_{\ln a}^{\ln b} A(p)e^{-u}(2+2u+u^2)p^{-2}d\ln p,\qquad u=ph^2 .
$$
It gives .999999000752 at h=0, .999998949015 at h=.001, .735758882343 at h=1 and .406005849710 at h=2. The massless result nearly saturates the absolute bound.

## A real gate and its cost

The formal envelope with $|g(x)|^2=2\pi B^2 |x|\int_a^b A(p)e^{-px^2}dp/J(p)$ gives variance $(B\omega_c t_P)^2 F_{a,b}$. Choose g real even by taking the nonnegative root. Its value at zero vanishes, so f must contain both signs. It cannot be a positive holding profile. Parseval gives
$$
 \int |f(\tau)|^2d\tau = B^2\int_a^b A(p)\frac{dp}{pJ(p)}.
$$
To check J independently use the real-space tent difference $q(u)=(2-|u|)_+-(1-|u|)_+$. Its Fourier transform is Q. Thus $J(p)=\sqrt{\pi/p}\iint q(u)q(v)e^{-(u-v)^2/(4p)}du\,dv/2$. As p grows, $J\sim9\sqrt\pi/(2\sqrt p)$, so the gate norm squared grows as $2B^2 b^{3/2}/(27\sqrt\pi)$. Independent Gauss rules give 4.17212×10⁷ B² for the selected interval. For b infinite, $|g|^2\sim(\pi B^2/6)|x|^{-4}$ near DC and there is no finite-norm pulse. For finite b, the cusp $|g|^2\propto |x|$ still precludes compact time support because the squared spectrum of a compact pulse is real analytic. For the positive root the inverse has algebraic tails of order $|\tau|^{-3/2}$. Finite preparation and reset, actuator amplitude, visibility loss and branch-dependent supports require separate controls.

## A stronger obstruction to time truncation

No nonzero real pulse of compact temporal support and finite norm can have uniformly bounded response under the single calibration $F(r/2)\le1$ alone. For h≥1 take a single pole of weight $e^{h/2}/(1+h/2)$. For x≥h+1 integrate over z between 0 and 1 to obtain $P(x)\ge c_0 x^4 e^{h/2}/(1+h/2)$, with $c_0=(9/16)\int_0^1 Q^2 dz>0$. A uniformly bounded variance would force
$$
 \int_{h+1}^{\infty} x^4|g(x)|^2dx\le C_0(1+h)e^{-h/2}.
$$
Summing over integer bins and using reality gives $\int |g(x)|^2 e^{\delta |x|}dx<\infty$ for any positive δ below 1/2. Fourier inversion and Cauchy–Schwarz extend f analytically to a nonzero strip. Since f is zero outside its compact support this would force f to vanish identically. Each pole used here is an admissible positive measure. Their growing weights need not be physically perturbative. Uniform control of a time-truncated experiment therefore requires more input, for example a known ultraviolet residue envelope or an independently calibrated spatial response. Truncating an ideal temporal spectrum and explicitly switching a physical pulse are inequivalent.
