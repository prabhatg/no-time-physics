# What the measurements can decide

[Tensor and scalar inputs](tensor.py) · [Likelihoods](tensor.log) · [Wave inputs](propagate.py) · [Transfer forecasts](propagate.log)

## 1. A local total leaves too much breathing motion

Write $w$ for the fraction of Newtonian attraction in the trace channel. The fixed-screen model has $w=0$. The fixed-total model with multinomial susceptibility has $w=1/4$. A nonzero transverse trace means that a ring of probes expands and contracts in common. The tensor shears instead extend one direction while contracting the orthogonal direction.

|Published summary|Observed|Fixed total prediction|Residual in reported SD|ln BF vs GR|Fisher information for w|
|---|---:|---:|---:|---:|---:|
|[Cassini](https://doi.org/10.1038/nature01997), γ|1.000021 ± 0.000023|0.500000|−21,740|−236,314,745|7.56 billion|
|[Double pulsar](https://doi.org/10.1103/PhysRevX.11.041050), corrected decay / GR|0.999963 ± 0.000063|0.791732|−3,305|−5,462,344|175 million|
|[B1913+16](https://arxiv.org/abs/1606.02744), corrected decay / GR|0.9983 ± 0.0016|0.793302|−128|−8,207|267,026|

**Reject the fixed-total model under the stated transfer.** The fixed-screen pole predicts one in all three leading comparisons, so each such Bayes factor versus GR is one. There is no reward for matching GR by construction. Cassini measured the solar radio frequency shift through gravitational delay. Its interpretation assumes the same metric coupling to light, a measured solar mass parameter and no screening. The two binaries use eccentricities 0.087777023 and 0.617133. They retain standard masses, orbits, corrections and binding derivative as in [0440](../LAW-0440/tests.md). The predictions are leading flux ratios under that projection. The orbital response to a new strong-field theory is not known. The table assumes that the radiative memory affects propagation outside the source. A dissipative near-zone coupling to matter could introduce another source of orbital loss.

For each summary take $y\sim N(1+d w,\sigma^2)$, point priors at the candidate and zero, and use $\log B=[(y-1)^2-(y-1-dw)^2]/(2\sigma^2)$. Fisher information $d^2/\sigma^2$, power $\Phi(|dw|/\sigma-2.32635)$ for a one-sided 1% test, nominal unconstrained upper endpoint $(y-1)/d+1.64485\sigma/|d|$. Power against 1/4 rounds to one. Upper endpoints are $8.42\times10^{-6}$, 0.000169 and 0.00524 respectively. The large log ratios are mismatch diagnostics far outside validated Gaussian tails. Even twentyfold error inflation leaves each beyond five errors. No combination of correlated evidence or claims of raw-data significance.

Agent B also requested an **additive** $\lambda_B$ multiplying [0440's rest-density power](../LAW-0440/tests.md) on top of GR. This is a different benchmark. For the fixed screen $\lambda_B=0$. A positive additive mode with an unchanged tensor coefficient cannot describe the fixed-total prediction below unity. The double pulsar's one-sided upper endpoint for the additive template is 0.000400 and B1913's is 0.00554. Their Fisher information values are $7.00\times10^6$ and $1.11\times10^4$. The literal unit addition gives log factors −3,503,646 and −5,644. This exposes the cost of counting the same static strength twice.

## 2. The new frequency law is already under pressure

For $a=\sqrt{4\ln3}\,\ell_P$ from the earlier entropy convention, $h=a/(c\sqrt6)=4.61387\times10^{-44}$ s. Use $c=299792458$ m/s, $\ell_P=1.616255\times10^{-35}$ m and $\hbar=6.582119569\times10^{-16}$ eV s. The alphabet, entropy saturation, time conversion and unit memory coupling are assumptions. No number was fitted to GW residuals.

|Path in static space|Frequency|Amplitude relative to normal propagation|Phase shift, radians|Group shift, μs|
|---:|---:|---:|---:|---:|
|40 Mpc|30 Hz|0.99905|−0.000946|−7.53|
|40 Mpc|100 Hz|0.99426|−0.005759|−13.75|
|40 Mpc|300 Hz|0.97052|−0.029926|−23.81|
|40 Mpc|1,000 Hz|0.83350|−0.182123|−43.48|
|400 Mpc|30 Hz|0.99058|−0.009463|−75.31|
|400 Mpc|100 Hz|0.94403|−0.057592|−137.49|
|400 Mpc|300 Hz|0.74137|−0.299258|−238.14|
|400 Mpc|1,000 Hz|0.16183|−1.821229|−434.79|

These are model transfers at specified frequencies. A binary may have negligible emission in part of this band. For an adiabatically expanding flat universe with the bath comoving, replace $D/c$ in [the transfer](memory.md) by $\int_0^z(1+u)^{1/2}du/H(u)$ from local frequency redshift and the proper propagation interval. For illustrative $H_0=67.4$ km/s/Mpc and $\Omega_m=0.315$, at redshift 0.1 the effective path is 444.70 Mpc while the luminosity distance is 477.52 Mpc.

**Direct comparison of phase coefficients.** In [GWTC-4.0 II, equations 11–13 and Table 5](https://doi.org/10.3847/2041-8213/ae907a), the group-velocity convention uses an energy-squared correction $A_\alpha(pc)^\alpha$. Expanding the real wavenumber at fixed $\omega$ gives $\delta k/k=-A_{2.5}\sqrt{\hbar\omega}/2$. Equating the phase terms gives

$$
A_{2.5}=2b\sqrt{h/\hbar}=+6.924\times10^{-15}\ {\rm eV}^{-1/2}.
$$

The **phase-only** combined 90% credible interval is $[-1.22,0.15]\times10^{-14}$ in these units. The prediction is 4.62 times the positive endpoint. Thus that phase-only comparison disfavors this value. The linked model also changes amplitudes across the same band, affecting inferred distances, populations, waveforms and selection. The published posterior is not a confidence interval for this joint transfer. There is no five-standard-error result or model-specific Bayes factor from those quantiles. The switch from older particle-velocity conventions matters. A global sign or power change to fit would break the frozen law.

## 3. Independent channels and limits

* [GWTC-4.0 I, polarization comparison](https://arxiv.org/abs/2603.19019) gives combined $\log_{10} B$ versus tensor of about −14.72 for pure scalar and −0.20 for tensor plus scalar with about ±0.57 uncertainty for the mixture. Their polarization priors and waveform freedom differ from a fixed trace fraction. Pure scalar odds cannot be assigned to the fixed-total theory. On polarization content alone the fixed-screen hypothesis coincides with tensor GR.
* [NANOGrav 15-year transverse-mode search](https://doi.org/10.3847/2041-8213/ad2a51) mildly favors Hellings–Downs correlations over scalar transverse and reports little gain for adding the latter. An [independent study](https://arxiv.org/abs/2310.11238) gives about 2.5 for tensor over pure scalar using the same dataset. At 10 nHz over 400 Mpc the propagation exponent is only $5.76\times10^{-17}$, so the tensor angular pattern is effectively unchanged. A joint source-population prior would be needed to convert a radiation fraction into background odds.
* [GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834) give a conditional speed window $[-3\times10^{-15},7\times10^{-16}]$. The predicted group speed excess at 100 Hz is $3.34\times10^{-21}$ for ordinary photons. The 40 Mpc timing change is negligible compared with source latency. The result cannot test the extrapolated high-frequency front. The quoted bound is not a Gaussian likelihood.
* A universal extension to **photons** of the same absorption law would be untenable. At optical frequencies about 499 light seconds at 600 THz would give X ≈ 10,260, essentially extinguishing sunlight. This law acts on the tensor gradient only. Universal sourcing of a tensor by all energy does not imply identical dissipative responses of photons and tensors. Explaining the selectivity remains open.

## 4. A test that can actually reject the memory hypothesis

Use independently localized binaries with source-frame inclination and distance priors where possible. Modify both tensor polarizations by $\exp[-(1+i)\epsilon X]$ before applying detector responses in the stated Fourier convention. Compare $\epsilon=1$ to zero and to independently variable phase and loss. Refit source parameters, calibration, lensing, population and selection under each hypothesis. Blind injection recovery before interpreting catalog differences. Do not treat distance inferred assuming GR as a fixed input.

For a waveform divided by its predicted source shape, the second difference at 50, 100 and 150 Hz cancels constant gain in log amplitude and affine phase. Both differences should be −0.001098 at 40 Mpc and −0.010981 at 400 Mpc. A pure dispersive rival changes phase alone. Ordinary gapped viscous memory gives loss proportional to $f^2$ in the infrared. At 400 Mpc a single difference needs independent per-bin SD below 0.000964 in log amplitude or radians for 1% size and 99% power under a known Gaussian null. Real noise and waveform residuals are correlated.

As a planning exercise take 120 logarithmic frequencies from 25–350 Hz with equal squared SNR per bin and whitened independent quadratures. Project the phase template off a constant, linear time and Newtonian chirp power $f^{-5/3}$. At 400 Mpc the linearized Fisher information for $\epsilon$ divided by total SNR squared is 0.00959 with only a free amplitude normalization, 0.00191 after adding a log-frequency tilt and 0.0000676 if the gain can mimic $f^{3/2}$. Required SNRs are approximately 48, 107 and 566. If calibration or sources can mimic both curves the information vanishes. These are synthetic estimates. No raw strain or archival likelihood was fitted.

## 5. Exploratory injection after reading Table 5

[Implementation](inject.py) · [Recovery record](inject.log). This is a deliberately simplified, unblinded stress test. Use the same frequency grid, fixed orientation and source normalization, no cosmological redshift, 400 Mpc and unit response. After division by the GR source shape, inject $e^{-(1+i)X}$. Fit gain $g=400\,\mathrm{Mpc}/D_{\rm fit}$, phase intercept, time, a chirp coefficient and a multiplier $p$ of the phase curve. Recover the intrinsic strength as $gp$. The paired fit also includes $e^{-pX}$. The phase-only fit leaves that factor out. All fits start with unit gain and zero corrections. The finite parameter boxes and unresolved-run rules are in the code.

In the absence of noise, the phase-only curve can match every phase with $p=1$. The triangle inequality shows that this maximizes the absolute correlation with the true complex signal. Its least-squares gain is then the mean amplitude, 0.914196. Thus inferred distance is 437.54 Mpc and recovered strength 0.914196. The paired fit recovers the injected 400 Mpc and strength one. The phase-only fractional RMS residual relative to unattenuated unit strain is 0.08387. **Distance bias alone does not bridge the factor of 4.62** in this toy comparison.

|Unattenuated reference SNR|Template|Recovered strength, mean ± sample SD|Mean χ², nominal 235 degrees of freedom|
|---:|---|---:|---:|
|100|Phase only|0.935 ± 1.211|306.87|
|100|Paired|1.015 ± 0.131|235.04|
|300|Phase only|0.941 ± 0.468|870.99|
|300|Paired|1.002 ± 0.047|236.49|

Seed 441, 128 independent complex Gaussian noise draws per SNR, shared across templates. All 512 fits converged inside bounds. Each real quadrature has SD $\sqrt{120}/\mathrm{SNR}$. These are local optimizer results with no detector noise spectrum, spins, mass-amplitude coupling, selection, calibration drift or realistic merger model. This diagnostic cannot recalibrate a published catalog posterior. A blinded strain-level study is still needed.
