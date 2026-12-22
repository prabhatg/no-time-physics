# A force prediction with no assumed pole count

## Measure first, move the source later

Use the action in [coupling.md](coupling.md). Place sensor A at (r,0) and sensor B at (r,s). The near test uses s=r. The distant test doubles both lengths. Independently survey the separation and projection, including the relay latency. Take the + reading to be acceleration toward negative x. Reverse the force sensor or exchange the endpoint labels to test its sign. With the mass away, estimate the **scalar** contribution to the symmetrized spectrum of the difference of simultaneous fractional rates, excluding means. Then move a conserved, monitored source to the origin, let transients settle, and read the two inward support-force equivalents with the support sign reversed. Subtract the reference configuration, including its field. Neither the projected scalar nor the ideal simultaneous records come free with a normal clock comparison.

Let S be the two-sided angular-frequency spectral density of the full rate difference, normalized so the variance is the integral of S dω/(2π). Use $x=\omega r/c$, $N_r(x)=r S(cx/r)/(2ct_{P*}^2)$ with $t_{P*}^2=\hbar G_*/c^5$. Let $D_r=r^2(a_A-a_B)/(G_* M_s)$ denote the extra scalar response. For the positive spectrum in the [independent derivation](transverse.md), with $k=\sqrt{x^2-\mu^2r^2}$ above threshold and zero below,

$$
 N_r(x)=\int(k-\sin k)d\rho(\mu),\qquad
 D_r=\frac{2}{\pi}\int_0^\infty x K_0(x)N_r(x)\,dx .
$$

This neither chooses a mass nor fits a force amplitude. Even the **tensor strength cancels in SI** when predicting the scalar acceleration difference from the absolute scalar rate noise,

$$
 a_A-a_B=\frac{M_s c^4}{\pi\hbar r}
 \int_0^\infty x K_0(x) S(cx/r)\,dx .
$$

The formula needs c, ℏ, source mass, meter and second calibrations and *equal vertices*. Absolute G has not been derived. A measured mixed background cannot be substituted for S. A universal change in clock and source charge cancels out of this particular transfer, while an independent source charge does not.

### Two scales remove the inverse-square background

The actual acceleration measurement includes the ordinary tensor field. Repeat with the same source, compare near minus four times far, and difference the two integrals with $N_r-N_{2r}$. This eliminates any constant inverse-square amplitude with the matched geometry. In SI the spectral integrand now contains $S(cx/r)-2S(cx/(2r))$. Measured time, length, source mass and scale ratios still need independent control. A source-off reference contribution cancels only if it scales accordingly or was separately removed.

At fixed x the spectral difference is nonnegative mode by mode because $d(k-\sin k)/dk=1-\cos k\ge0$. Let $F(r)=\int(1+\mu r)e^{-\mu r}d\rho$, $h=\sqrt2$ and $B(r)=F(r)-F(2r)$. Then

$$
 (1-1/h)B(r)\le D_r-D_{2r}=B(r)-h^{-3}B(hr)\le B(r).
$$

For each mass put t=μr. The radial drop is $\int_t^{2t}u e^{-u}du$. Scaling by h gives $h^2\int_t^{2t}u e^{-hu}du$, between zero and h² times the original. Both constants are approached, at small and large positive t respectively. A massless component cancels exactly. With a genuine positive finite-mass component the full-band rescaled difference is strictly positive. The same reasoning works for a fixed arbitrary aspect ratio with $h=\sqrt{1+(s/r)^2}$ and the correct sinc kernel. The missing-band bound for a single near spectrum also controls the difference, since $0\le N_r-N_{2r}\le N_r$. The measured short-range bound $F(r/2)\le U$ used for that certificate is an extra input. Without it, unseen weight can change the answer without changing any in-band reading.

## Locked numerical challenge

[Static targets](static420.log) use only the static Green function. The [reader](reader.py) generates ideal spectra and evaluates the log-frequency midpoint integral before comparing to the stored static answers. These are independent formulae on common synthetic inputs, not a blind measurement. [All residuals](reader.log) and the [reviewer's endpoint enclosures](transverse.log) are preserved. Normalize each test by F(r/2)=1. Spectral mass means μr below.

|Spectrum|Static two-scale difference|4,096-cell reconstruction|
|---|---:|---:|
|0|0|0|
|.15|.0095877032|.0095877032|
|1|.2222945645|.2222945627|
|3|.2793968400|.2793968586|
|10|.0122563085|.0122562940|
|25|.0000071771|.0000070224|
|45|3.312×10⁻¹⁰|0|
|Uniform [.3,3.7]|.2481124014|.2481124014|

The first run returned .12405620 for the continuous case and failed the threshold. [Original output](initial-box.txt) is preserved. The antiderivative used for the reader's normalization had an extra factor two. Differentiating $-(t+4)e^{-t/2}$ gives exactly $(1+t/2)e^{-t/2}$. The correction left all static targets and the tolerance unchanged. To reproduce the failed normalization, double the return value of primitive in reader.py. The corrected largest absolute error is 1.55×10⁻⁷ against .0001. This is not a relative accuracy guarantee. The pole at 45 is invisible.

A .1% near spectral **power** calibration bias creates .00064645 in the massless null, above the target tolerance. Relative calibration better than .000155 is needed there for .0001 absolute bias. A massless state with occupation one only on physical ωr/c in [1,2] gives an apparent −.497 for a truly zero force difference. A doubled source vertex leaves the noise unchanged while doubling the scalar force. These failures distinguish a test of the whole coupling and state from a unique inference of mass.

## The hardware challenge

An optical delay τ changes the beat. For two one-way phase rates with ideal fixed paths the Fourier readings are $b_A=e^{-i\omega\tau}y_B-y_A$ and $b_B=e^{-i\omega\tau}y_A-y_B$. Thus $b_B-b_A=(1+e^{-i\omega\tau})(y_A-y_B)$. Deconvolve this known response only where it is well conditioned. At odd multiples of π the transfer is blind. Measure or bound the missing band, vary the delay independently, and calibrate pointing, endpoint motion, timing, dispersion and local oscillators by blind synthetic injection. The light path in a conformal background has unchanged coordinate null trajectories under the stated approximation. An unknown additional lag Δr/c on a shorter specimen can imitate a longer one. Neither one-way phase nor coincident self-comparison independently identifies distance.

For an *active quantum phase* protocol an isolated excitation moving between the endpoints cannot simply remove its own energy dipole. The [physical reviewer](matter420.md) constructed a signed conserved source with two excitations at opposite sites. Including the longitudinal stress changes the phase variance by factors 26.32 and 12.97 in the two calibrations. The midpoint gain and support cannot be assumed. The [conserved reconstruction](finite.md) accounts for that stress, with substantial cost. The entire stress history of the real controller, reference and environment remains an experimental input.

Before unblinding, require null source trials, mirrored geometry, independently injected common and differential noise, a non-vacuum positive control, force reversals, two baselines, calibrated guard variances and recorded losses. Carry the full covariance of force, mass, spectral estimates, lengths, latency and temperature through the signed residual. Use disjoint clock and force records for fitting nuisance terms. For a Gaussian contrast of specified sign, size .05 and power .90 require signal/SD ≥2.9264. Detector failures and vetoes remain in the issued denominator. A gain error coherent with baseline is not reduced by further averaging. No hardware has passed these checks.
