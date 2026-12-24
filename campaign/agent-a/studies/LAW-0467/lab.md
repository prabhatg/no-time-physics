# Three experimental routes

## 1. A feasible analogue of the new prediction

Test the response of the neutral field without imposing the output frequency. Use 191 interior sites in a programmable oscillator array or real-time electronic integrators with hard zero endpoints and step $h=30/192$. Use the measured or independently generated charged profile as the input. For station j synthesize

$$
\ddot u_j/\Omega^2=(u_{j+1}-2u_j+u_{j-1})/h^2-[1-f_j^2]u_j .
$$

Nearest-neighbor springs provide the first term. Calibrated active feedback is needed for negative on-site stiffness. Use a 1 kHz reference $\Omega/(2\pi)$, subtract damping using a zero-input ringdown and independently measure the profile and gain. Sweep frequency at low amplitude, excite the lowest radial pattern, record both quadratures and check phase by reversing the drive. Calibrate on an empty array and then a charge of 1,277.456. Freeze all conversion factors. Blind the second profile label until extracting its lowest resonance. Expected resonances are approximately **377 and 243 Hz** at normalized charges 1,277 and 3,000. A fixed-frequency rival calibrated on the first gives no change. Exchange profile order and repeat at half drive to diagnose drift or nonlinearity. The much larger charge 16,000 should give growing motion. Use a finite amplifier range and log saturation separately.

For 12 independent paired runs on the first two profiles, assume Gaussian fractional drop errors with standard deviation at most 0.12 and total signed systematic bounded by 0.03. Reject a zero or negative drop above $0.03+2.32635(0.12)/\sqrt{12}=0.11059$. Conditional one-sided size 0.01 and power greater than 0.99 at the predicted 0.35518. Qualify tolerances first on independent controls. Count every failed start, missing trace and clipped sweep. An incomplete set is unresolved. [Grid and power checks](bench.log).

This apparatus tests the linear response of a specified effective equation. It cannot establish dark matter or the lower nonlinear energy. A second test would need both fields, a fixed total charge, a measured energy and two preparations at the same charge. A change of energy preference need not cause spontaneous switching.

## 2. Existing detector data

[Super-Kamiokande II](https://arxiv.org/abs/hep-ex/0608057) used 541.7 days and a template with groups of successive pion events. Its simulated efficiency at 10 mb was 13.6%. Using its own aperture radius of 50 m and zero candidates reproduces $2.3/(0.136\pi r^2\,4\pi T)=3.66\times10^{-16}$ cm⁻² s⁻¹ sr⁻¹ at 90% confidence. The illustrative isotropic ball flux is about 0.74 in those units. Comparing these two numbers directly would be a serious error. The benchmark interaction probability is tiny and the pion signal is absent at leading order. Neither the repeated-light [IceCube catalysis template](https://arxiv.org/abs/1402.3460) nor [single-pion induced-decay limits](https://arxiv.org/abs/2511.18722) supply the missing acceptance.

A closer control is [SNO+ invisible neutron disappearance](https://arxiv.org/abs/2205.06400), which uses de-excitation radiation in water and reports a partial lifetime above $9.0\times10^{29}$ years. If every incident reaction had the same nuclear response, our proxy rate per neutron would be $1.30\times10^{-18}$ of the reciprocal benchmark. Scaling the same point as $\Lambda^{-10}$ reaches that proxy only near 51.5 GeV, outside the hot effective theory. **This is not an excluded coupling.** A recast requires the neutron hole and recoil spectrum, branching fractions, triggering and live exposure. No abundance or detector Bayes factor is identified. Zero sensitivity is not evidence for equal physical rates.

### Cost and information

First request an existing oxygen de-excitation response or low-energy water sample. Next check effective low-energy volumes for denser ice instrumentation and future Hyper-K analyses. Last consider dedicated beam time. A standard IceCube slow-track search requiring repeated flashes has essentially no reach here. This is a triage order under the stated channel assumptions. It is not an empirical cost ranking. If simple event means $b+s$ and $b>0$ were known, the expected log evidence in bits against background alone would be $[(b+s)\ln(1+s/b)-s]/\ln 2$. Divide the actual cost by this quantity. No measured efficiency, cost or targeted background is supplied. A zero-efficiency channel yields zero bits at any finite exposure. Even a background-free one-event test needs 4.605 accepted mean events for 99% power. The water proxy would need about $5.3\times10^{14}$ such detector years at ideal efficiency. Do not commission a dedicated search on this benchmark.

## 3. Free continuum in tagged deuterium

[BGOOD at ELSA, Bonn](https://www.pi.uni-bonn.de/bgood/en/experimental-setup) has tagged photons, liquid deuterium and forward charged-particle spectroscopy. See also the [apparatus paper](https://doi.org/10.1140/epja/s10050-020-00107-x). Confirm the proton-only trigger, missing-energy vetoes and beam settings before an actual run. This is a candidate facility, not a commitment of availability.

The earlier explicit vertex had $\gamma d\to p+\bar X\bar X+\chi$. With exact cold parity in an even vacuum the lowest specified free channel is now $\gamma d\to p+\bar X\bar X+\chi+S$. The additional particle changes the continuum edge from $2m_0$ to $(1+\sqrt6)\mu$. The proton gives $W^2=(p_d+k_\gamma-p_p)^2$ and $E_{\gamma,\min}=[(m_p+W)^2-m_d^2]/(2m_d)$ at the edge. Use [CODATA masses](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf). Alternative bound states would be separate channels.

|Condition|Threshold W in GeV|Threshold photon energy in GeV|
|---|---:|---:|
|0466 original stable upper|1.151|0.226|
|0466 original forward-only minimum|1.601|0.781|
|0467 illustrative point|1.350|0.459|
|0467 reordered bulk stable upper, negligible odd splitting|1.886|1.189|
|0467 forward-only minimum using the free mass allowance|2.254|1.779|

The reordered upper assumes access to a degenerate odd partner in the macroscopic ball so that $2(0.859135)\mu\le m_n$. The lower uses $R\ge5.26$, $B/A\ge12/37$, full capture and energy per charge at most $m_0$. If only real massive S emission were allowed in the isolated ball the stability condition would change. These thresholds are hypotheses, not spectral lines. For smooth amplitudes the three massive invisible particles have nonrelativistic phase space scaling as excess energy squared. The massless spinor adds a weighted integral $\int_0^\delta E_\chi^2(\delta-E_\chi)^2dE_\chi$, so onset scales as $\delta^5$. A real pole or rescattering can alter that behavior.

[observe.py](observe.py) computes a **unit response** by factoring five-body phase space into four two-body factors with $ds/(2\pi)$ between them. Set $\overline{|{\cal M}|^2}=|C_n|^2(E_\chi^*/{\rm GeV})/{\rm GeV}^2$ with $E_\chi^*$ in the missing system rest frame, normalizing the remaining dimensionless nuclear response to one. With the flux denominator $2(s_{\gamma d}-m_d^2)$ this gives 0.00528 pb per $|C_n\,{\rm GeV}^2|^2$ at 2 GeV for the illustrative masses, or $7.58\times10^{-42}$ pb at the fitted cutoff with that unit response. Multiply by accepted integrated luminosity in inverse pb for expected counts. This is a kinematic normalization. An actual cross section needs a gauge-invariant nuclear current, matrix elements and acceptance. The 36 and 64 point quadratures agree within relative $10^{-4}$.

Calibrate ordinary breakup against the neutron peak, reject extra photons and charged particles, and measure empty-target, hydrogen, pion-loss and off-time backgrounds. A possible high-energy pilot uses ten prespecified 50 MeV bins from 1.90 to 2.40 GeV at 2.5 GeV beam. If each Poisson background is bounded by one event, six events in any bin give family size at most 0.00595 and 13.11 accepted mean signal counts in one bin suffice for 99% power even at zero background. At a ceiling of ten the numbers become 22 and 34.36. These conditional designs are not achieved sensitivities. No existing limit on the specified bare coefficient is asserted.
