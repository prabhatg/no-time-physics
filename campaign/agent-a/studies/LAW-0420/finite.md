# A conserved clock protocol, and what finite gates can recover

The [physical audit](matter420.md) supplies a conserved, signed four-site source including actuator stresses. It identifies why preparing a difference of clock excitations is not equivalent to measuring the two-site vacuum field. The [amendment](support-lock.md) proposes a new readout for this source. The [independent check](repair.md) proves the integral identity and challenges its implementation. Here are the operational consequences.

## Use the controller as part of the observable

Use dimensionless time τ=ct/r. Two branches place equal excitations at ±2r or ±r. Include momentum flow and longitudinal stress so the branch difference is conserved, with no net change in energy or dipole. The geometry defines a signed smearing of the trace for an arbitrary temporal envelope. For a real apparatus the reference, recoil and switches must implement this smearing. A positive background stress common to the two branches cancels at linear order. This prescription does not prove a microscopic implementation or allow instantaneous transport between sites.

In dimensionless frequency x the directional average of the squared trace gives the spectral function P in [repair.md](repair.md). Positivity comes from squaring the amplitude of the **whole** conserved difference. Dividing the Laplace-weighted spectral moment by the known controller factor J gives

$$
 H(p)=\int_0^\infty e^{-pv} v^2 C(v)dv,\qquad C(v)=\rho(\{\mu:(\mu r)^2\le v\}).
$$

Here v is a squared transverse energy in the chosen units. The angular variable has been integrated out. The identity uses the transverse momentum information carried by the isotropic field and the factor $x^2-z^2$ in the full stress trace. The scalar radial strength is $F(r)=\int_0^\infty A(p)H(p)dp$. For the finite range [a,b]=[.005,10⁶], the analytic truncation error is at most $1.000002\times10^{-6}U$ given $F(r/2)\le U$. To recover the transverse difference, combine radial estimates at r and √2r with the geometric projection, or compare directly to a radial force meter. The second protocol changes the pulse geometry as well as the observable.

[Applied-gate quadrature](gates.py) uses axial momenta, integrates the on-shell transverse energy by Laguerre quadrature and checks against the Laplace expression. [Scores](gates.log) at two resolutions cover all eight measures. For the normalized unit-range pole the radial strength is .80870755. Dropping the longitudinal stress would infer .02066341. In the continuous case the corresponding pair is .62761372 and .01578596. None of these is a measured force. [Independent pole and real-space calculations](repair_check.log) reproduce the aperture cost.

### The ideal gate is not finite in time

Write $W(x)=2\pi|x|\int_a^b A(p)e^{-p x^2}dp/J(p)$. A real envelope with squared Fourier magnitude W would give phase variance $(\omega_c t_{P*})^2 F_{a,b}$. Its squared norm is about 41.72 million in dimensionless time. An overall gain can be used if independently measured and divided out in power. Sign-changing controls are necessary. The cusp at zero frequency precludes compact time support. Even arbitrarily small window leakage cannot be bounded uniformly over all positive spectra with just the static calibration. [The high-mass proof](repair.md) constructs increasingly heavy poles whose force is bounded but whose weight grows exponentially. Restricting the high-frequency spectrum for independent physical reasons can change this conclusion.

## An additional measurement that suffices for finite duration

This exploratory extension replaces a high-frequency prior by a measured, finite **upper bound on a control variance**. It does not use a one-shot truncation of the ideal pulse.

Let $b_0(\tau)=e^{-\tau}/(1-e^{-1})$ on [0,1], zero elsewhere, and let h be its fourfold convolution. Its support is [0,4]. With q=exp(−1),

$$
 |\hat h(x)|^2=\frac{1}{(1+x^2)^4}
 \left[\frac{(1-q)^2}{1+q^2-2q\cos x}\right]^4
 \ge (1+x^2)^{-4}.
$$

The pulse has no real spectral zeros. Use the conserved source with h and measure its dimensionless scalar phase variance $C_h(0)\le V_0$, normalized by $(\omega_c t_{P*})^2$. Require a finite, independently certified upper bound, including any noise subtraction. If no bound can be obtained, this extension gives no precision guarantee.

Measure the symmetrized covariance $C_h(t)$ between h and a delayed copy using one quarter of the difference of the variances of the sum and difference drives. If a branch visibility is used, take its small-drive second cumulant. For a Gaussian vacuum the exponent is exact. A linear conditional phase must be removed independently. Use identical reference histories or explicitly model their stress changes.

Set $R(x)=W(x)/|\hat h(x)|^2$, and $k(t)=\int R(x)e^{ixt}dx/(2\pi)$. R is even, continuous, integrable, smooth off zero with a finite derivative jump. Twice differentiating gives a finite signed measure. If $b_0^*=\|R\|_1/(2\pi)$ and $b_2^*=\|R''\|_{\rm TV}/(2\pi)$ then

$$
 |k(t)|\le\min(b_0^*, b_2^*/t^2),\quad
 F_{a,b}=\int_{\mathbb R} k(t) C_h(t)dt,\quad
 \left|\int_{|t|>L} k(t) C_h(t)dt\right|\le 2b_2^* V_0/L .
$$

This follows by integration by parts, spectral inversion and $|C_h(t)|\le C_h(0)$. In the integral the two factors of the compact pulse cancel. Absolute integrability justifies exchanging expectation with integration. Every retained pair lasts at most L+4 gate units. The extra variance input can fail for precisely the large hidden residues in the counterexample. An observed rate of acceptance depending on t would require weighting and a demonstrated selection model.

For simulation or sampling, draw a lag on [−L,L] with density proportional to |k|. Multiply its measured covariance by the sign of k and the interval integral of |k|. Conditional on unbiased covariance estimates the mean targets the truncated integral. For independent estimates with uniformly bounded second moment M the sampling SD is at most $4\sqrt{b_0^*b_2^* M/n}$ at n accepted draws. A fixed systematic error ε can contribute up to $4\sqrt{b_0^* b_2^*}\,\epsilon$. These statements require separate control of the variance estimator, state preparation, actuator gain, retarded signals and clock readout. This is a finite-support existence argument under extra measurements, not a practical sensitivity prediction.

[Cost calculation](guard.py) uses a crude analytic majorant. On the positive axis expand $j=x(1+x^2)^4$ and write $D=[(1-q)^2/(1+q^2-2q\cos x)]^4$. For $\ell=2q/(1-q)^2$, bound $D,|D'|,|D''|$ by $1,4\ell,4(\ell+\ell^2)+16\ell^2$. Apply the product rule to $jD e^{-px^2}$, replace each term by its absolute majorant, integrate monomials against the Gaussian and add the derivative jump at zero. [Two numerical resolutions](guard.log) give upper estimates 4.18×10⁷ and 3.03×10¹⁴ for the two kernel constants. These are floating estimates of analytic bounds, not interval certificates. Even for unit V₀ a sufficient L at .0001 tolerance from this loose estimate is about 6.1×10¹⁸, around 640,000 years at r=1 km. It is not a necessary time. A far tighter physical spectral bound or a different scaled detector family would be essential.
