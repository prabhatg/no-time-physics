# Independent physical audit of a force-to-clock transfer

[Evaluator](matter420.py) · [Synthetic checks](matter420.log)

The reviewer received the proposed universal linear coupling to the stress trace, the positive spectral hypothesis and the force-to-clock question. These tests are independent of the main evaluator. They are exploratory. No hardware observations enter.

## Absolute normalization

Take canonical scalar fields coupled linearly with magnitude β/M to the trace, with M the reduced Planck mass and M⁻²=8πG in natural units. Equivalently take a matter metric multiplied by exp(2u), where u=βφ/M at linear order. Assign weight dα=2β² per pole, or the corresponding positive measure for a generalized free field. Here G is the separately calibrated tensor strength. For weak nonrelativistic compact masses the scalar static Green function exp(−μr)/(4πr) gives a fractional lapse perturbation

$$
 u(r)=-\frac{G M_s}{c^2 r}\int e^{-\mu r}d\alpha(\mu).
$$

In this expression μ is inverse Compton length and M_s is source mass. The scalar acceleration magnitude is c² du/dr. The tensor lapse can be included in static formulas by adding unit weight at μ=0. A massless scalar can be absorbed in a purely mechanical calibration of G. A separate photon or tensor calibration is needed to isolate that residual.

In a Lorentz-invariant ground state the canonical positive-frequency measure at fixed mass reduces after angular integration to $p\,d\omega/(4\pi^2)$ times sinc(pR) in natural units, from $d^3k/[(2\pi)^3 2\omega]$. With the same coupling and SI angular frequency the symmetric correlation between two points separated by R becomes

$$
 \frac12\langle\{u(t,A),u(0,B)\}\rangle =
 \frac{t_P^2}{\pi}\int_0^\infty d\omega\,\cos(\omega t)
 \int_{\mu c\le\omega} p\,\mathrm{sinc}(pR/c)\,d\alpha,\qquad
 p=\sqrt{\omega^2-\mu^2c^2},\quad t_P^2=\hbar G/c^5.
$$

This is a distribution to be smeared. The inner integral times tP² is the two-sided angular PSD with inverse measure dω/(2π). The one-sided PSD per hertz doubles it at ω=2πf. With Fourier convention exp(−iωt) for a drive, the outgoing retarded spatial kernel is exp(ipR/c)/R, using positive imaginary p below threshold. Its imaginary part times c equals precisely the p sinc factor above. The static, reactive and fluctuating terms therefore share the same normalization under these assumptions. A different state, screening, non-universal probe or an additional independent detector channel can break the inference.

## A sharp transfer with two force readings

Take a static point source and measure positive inward acceleration magnitudes a(r), a(br) with b>1. Write x=μr. Normalize the measure by weighting with $(1+x)e^{-x}$ and dividing by the integral, which must be positive. For 1≤s≤b define

$$
 q_s(x)=e^{-(s-1)x}\frac{1+sx}{1+x},\qquad
 H_b(x)=\frac{1-e^{-(b-1)x}/b}{1+x}=\int_1^b q_s(x)\frac{ds}{s^2}.
$$

The measured q=b²a(br)/a(r) is the weighted average of q_b. The signed clock reading $h=c^2[u(br)-u(r)]/[r a(r)]$ is the weighted average of H_b. These give

$$
 0<q\le1,\qquad q(1-1/b)\le h\le H_b(q_b^{-1}(q)).
$$

Indeed for 1<s<b the positive derivative ratio satisfies

$$
 \frac{d}{dx}\log\frac{q_s'(x)}{q_b'(x)}
 =(b-s)\left(1-\frac{1}{(s+1+sx)(b+1+bx)}\right)>0.
$$

Since q_b decreases strictly on x>0, q_s is concave as a function of q_b. Integrate its chord and Jensen bounds. A single mass attains the upper edge. A mixture of a massless mode and an increasingly heavy one approaches the lower edge at fixed q. This sharpness is over unrestricted positive spectra, with no limit on total ultraviolet weight. A required known tensor fraction or perturbative ceiling can narrow the envelope. The argument requires the same positive source weights at all radii. Composition changes, nonlinearities, screens and extended probe geometry require explicit new transfer functions.

The synthetic scalar residual uses M_s=1 kg, r=1 m, b=2, weight 10⁻⁶ at x=1. A competing positive two-pole spectrum at x=0 and 2 reproduces both accelerations. Its light force share is $[q_b(1)-q_b(2)]/[1-q_b(2)]$. It gives h=.39049405 against .40803014. The predicted fractional redshift difference is only about 9.58×10⁻³⁶. With exact force data and known Gaussian error on h, a one-sided size .05 test has .90 power at SD .0059924. Shared mass, radius, redshift, G and acceleration errors must be propagated in reality. Another acceleration at 1.5r also separates the examples. This is a synthetic transfer check, with no claim of attainability or compatibility with a particular survey.

## Which clock phase is physical?

A co-located oscillator with the same scalar response removes a common lapse. For a static source compare supported clocks at the two radii using a reciprocal phase link. In a purely conformal optical metric vacuum null rays keep their unperturbed coordinate paths and travel times. Frequency ratios at stationary endpoints retain the lapse difference. Clock redshift, endpoint motion and actually bending a ray are different measurements. Measure positions separately and reverse transmitter and receiver. Compare the settled field of an independently monitored mass arrangement with a reference arrangement. Include source displacement, support strain and any optical medium. Varying the total point mass in time without recording currents and stresses is not a conserved drive.

For dynamic coherence the observed phase is set by the **whole difference of histories**. An isolated apparatus initially identical in both branches cannot create a nonzero energy dipole difference with zero net momentum difference. A lone excitation swapped between two sites would require compensating motion or reference transport. Consider a more balanced pilot. Delocalize two equal clock excitations between the outer pair at ±br and inner pair at ±r. Use matched reference pulses and later recombination. On a stationary plateau the differential clock phase rate is twice the single redshift times the transition angular frequency. The following signed test source exhibits exactly conserved switching. It does not establish that a chosen laboratory implementer has this stress.

In signature (+−−−), coordinates (ct,x), let $Q(x)=(br-|x|)_+-(r-|x|)_+$, where subscript plus means positive part. Let $\chi=\hbar\omega_c f(t) Q(x)\delta^{(2)}(x_\perp)$. Set the nonzero contravariant components

$$
 \Delta T^{00}=\partial_x^2\chi,\qquad
 \Delta T^{0x}=\Delta T^{x0}=-\partial_0\partial_x\chi,\qquad
 \Delta T^{xx}=\partial_0^2\chi.
$$

Commuting derivatives give conservation identically. The second derivative of Q is the sum of outer deltas minus the inner deltas. Both total energy and dipole differences vanish. The signed flux and longitudinal stress represent transport and supports. The latter enters the trace. A causal device would need prior synchronization, explicit actuation and enough positive background energy. This example is a prescribed, signed linear probe. A scalar drive generated by a real apparatus must verify the source by independent calibration.

For a scalar plane wave let z=k_x r and v=ωr/c. The spatial trace factor including switching is

$$
 B=(v^2-z^2)\left[b^2\mathrm{sinc}^2(bz/2)-\mathrm{sinc}^2(z/2)\right].
$$

Keeping only energy density replaces v²−z² by −z². With $f(t)=\exp[-t^2/(2\tau^2)]$ integrate the symmetric PSD against $\omega_c^2|\hat f|^2$ and the angular mean of B². Explicitly for $d=\tau c/r$ and $y=pr/c$,

$$
 V=2(\omega_c t_P d)^2\int d\alpha\int_0^\infty
 \frac{y^2}{\sqrt{y^2+x^2}}e^{-d^2(y^2+x^2)}
 \left\langle B^2\right\rangle_{z=y\cos\vartheta}\,dy.
$$

For a free Gaussian field the visibility multiplier is exp(−V/2). Positive spectral weight alone fixes second moments, not higher cumulants. The evaluator integrates through y=12/d and compares 36 and 64 angular nodes. The omitted Gaussian tail is negligible at the quoted precision for x≤2 and d≥1 because the bracket is bounded by b²+1. At d=1 and 429 THz the predicted RMS for the two calibrated models is 3.633×10⁻³¹ and 2.714×10⁻³¹ rad. Including support stress multiplies variance by 26.32 and 12.97 respectively. In the massless long-window limit the ratio tends to $\langle(1-u^2)^2\rangle/\langle u^4\rangle=8/3$ for uniform u on [−1,1]. These numbers are conditional, not estimates of observed clock noise. The high-speed gate would require special controls. Any record of the branch left in those controls can destroy coherence.

The operationally strongest conclusion is that a shared scalar action allows a two-force redshift envelope while leaving a detailed timed response undetermined. A fundamental background with the same action and apparatus shares every prediction made here.
