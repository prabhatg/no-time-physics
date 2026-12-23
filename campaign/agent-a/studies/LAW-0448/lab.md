# An energy-transfer experiment

**Decisive question for an analogue.** Can repeated source pulses drive growing motion without measurable loss of source energy or work from the power supply? The mathematics requires a debit somewhere. This experiment separates three specified transfer laws. It does not turn voltage into spacetime curvature.

## 1. Driven test, estimated $100–500 in incremental parts

Use a four-by-four periodic array on a programmable logic board with two independent beam tracks, a current-sense resistor on each supply, a digitizer and an independent recorder. A shared timing oscillator, a known origin and sign, complete counter history and deterministic reset are resources. A pair of quadrature capacitors or two logged registers can store the projected wave. Digital modal energy and electrical dissipation must be reported in different units. For an independent transfer measurement, drive a separate sampled analogue integrator pair with the recorded projected current. Calibrate displacement per unit drive and feedback polarity with an impulse. Calibrate the small-wave-number slope with a longer test pattern or injected phase taps. Do not calibrate the diagonal response on the test data.

The two straight tracks in [the field calculation](field.md) give a signed force $F\cos(\pi n/2)$ including projection gain. Blind the analyst to the installed spatial filter. Save $h_0=h_1=0$ and all drive and receiver samples through 65 updates. Use the premeasured $F$ and read $Y=h_{65}/(32F)$, retaining the sign. Report the independent work sum $\sum F_n(h_{n+1}-h_{n-1})/2$. The measured recurrence should account for damping, digitizer loading and all reset energy. Reject the ideal comparison if independently measured residual damping, gain, frequency or phase errors exceed the total allowed bias. A programmed recurrence alone tests implementation.

|Spatial law after low-frequency calibration|Predicted Y|Work through 64 in units of $F^2$|Second free phase in radians per tick|
|---|---:|---:|---:|
|Frozen filter|1|512|1.251700|
|Slope 1/6|.018199|.150812|2.461919|
|Frozen filter plus $.02X(X-1)$|1|512|1.395134|

The second free phase uses $X=2$, e.g. $(\pi,\pi,0)$, by an independent impulse with the beam off. The last filter matches zero momentum, the first dispersive coefficient and the entire primary trace. Its added coefficient is exploratory. The extra mode can discriminate it. To check stability on $0\le X\le3$, its filter stays positive and $Xf^2$ has its interior maximum at the first root of $1-3(\alpha+.02)X+.1X^2=0$, below .56 in value. Additional filter coefficients can still defeat two modes.

**Decision.** Primary against the slope-1/6 rival, 16 fresh full preparations per decision. Conditional on valid resets assume independent Gaussian record errors of SD at most .25 and a shared additive bias of magnitude at most .05. Reject that rival if the complete mean exceeds .5. Separately report any clipped, lost, silent, revoked, invalid or unresolved record. One such record makes the entire run inconclusive. Demand probability of any loss ≤.002 from prior qualification. Do not replace a lost run. Treat errors as latent before losses with the stated bounds, even if failures are correlated with signal. The conservative rival mean bound .125 before bias gives size ≤$9.97\times10^{-8}$ and power at least $\Phi(7.2)-.002>.9979$, exceeding the .01/.99 design. These are design requirements, not measured performance. A zero drive has no normalized score, so retain its raw output as a leakage check.

At SD .25 the Fisher information for the biased mean is 256. Without an external bias bound the physical mean is unidentifiable. The two least-separated conservative point means .175 and .95 give expected natural log likelihood ratio 76.88 under .95. For those point alternatives and equal prior odds this is the expected log Bayes factor, not evidence collected. The matched rival has log ratio zero at identical noise laws. A second independent phase test with 16 blocks, SD .04, bias .01, midpoint 1.32342 and the same completeness budget has over six standard errors per side. Treat it as exploratory. Calibrate phase separately to avoid treating a common clock error as independent.

Reverse both beams, shift the launch phase by one tick, double pulse spacing, and inject two opposite drives. Under linearity the complex responses conjugate under spatial reversal with the corresponding phase convention, shift with the drive time, select different harmonics with spacing, and cancel for opposite drives. Gate the receiver a tick early to expose a false null. A four-cycle drive alone supplies the needed periodic structure, so a matching primary is no evidence for emergent clocks.

## 2. Reciprocal test, estimated $500–2,000 with shared instrumentation

This alternative was designed after the failure. Build a localized internal coordinate $U_n(x)=u_n\delta_{x0}$ on a line and impose

$$
\rho=\rho_0+D_x^2 U,\quad J_x=-D_tD_x U,\quad S_{xx}=D_t^2 U .
$$

Here $\rho_0$ is one unit on sites $-1,0,1$, zero elsewhere. Extend with zero transverse components. Commuting differences give the same four identities identically. Total source energy is three, its second moment is $2+2u$, and stress alternates in sign. The virial obstruction is evaded through tension. This source describes a linear redistribution about a static support. Its monopole omits the quadratic oscillation energy. It cannot yet be used as the full source of its own gravity.

Couple one transverse wave mode $h$ propagating perpendicular to x. The interaction $hD_t^2u$ gives derivative mixing by summation by parts up to sign. Absorb projection and sign into a chosen $g$. With $z=(u,h)$, use the reciprocal analogue action

$$
L_{n,n+1}=\tfrac12(z_{n+1}-z_n)^T M(z_{n+1}-z_n)-\tfrac12 z_n^T K z_n,\quad
M=\begin{pmatrix}1&g\\g&1\end{pmatrix},\quad K=2I .
$$

It yields $M\Delta_t^2 z=-K z$ with conserved energy $[(\Delta z)^T M\Delta z+z_{n+1}^TK z_n]/2$. At $g=.2$ the squared discrete frequencies $4\sin^2(\omega/2)$ are $5/3,5/2$, strictly inside the stable band. The positive energy contains the mixed term. Neither separate oscillator energy need be conserved. With $z_0=(.1,0)$ and centered initial velocity zero, [1,024 steps](binding.log) keep energy within $10^{-12}$, wave amplitude reaches .099769 and density exceeds or equals absolute site stress throughout. At $g=0$ there is no transfer. The phase rates are 1.403348 and 1.823477 per tick. The clock reads the beat through repeated energy returns. Its frequency and the three-site structure remain supplied.

Use two sampled resonators with reciprocal capacitive coupling or digitally implemented symmetric feedback. Set each uncoupled phase to $\pi/2$, calibrate the off-diagonal inertia independently, then disconnect the drive. Compare return beats, both eigenphases and the total including cross energy. A one-way coupling can mimic driven response but misses the return and splitting. A continuous LC network needs a discretization map before comparing phases. Record parasitic work separately. The most useful follow-up measurement is the return with the external drive disconnected. The analogue checks reciprocal work in one sector. It has no dynamical center of mass, no self-weight, no full gravitational stress and no claim to measure Newton's constant.

## 3. Physical extension

A time-variable quadrupole measured simultaneously by local displacement and a remote gravity sensor would test stress transfer in nature. It would require a derivation of the source normalization, a complete reaction law and gravity backgrounds. No credible sensitivity budget or decisive physical experiment follows yet. Defer construction. The two lower-cost figures above are planning estimates excluding labor, not vendor quotes.
