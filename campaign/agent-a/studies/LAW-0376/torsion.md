# Can a pendulum's thermal noise predict the energy lost per cycle?

[Local design freeze](torsionplan.md) · [Arb calculation](torsion.py) · [Results](torsion.log)

At 8.4 Hz the modeled free thermal motion predicts **0.625 nrad of driven quadrature**, or **1.96 × 10⁻²³ J per cycle**, under a 10⁻¹⁴ N m peak torque. The much larger in-phase displacement makes an error of just **3.9 ns** in the phase reference worth 1% of the signal. This is a prospective calibration of a known fluctuation–dissipation relation. No raw data or independent driven observations entered these calculations.

## What is measured first

Use the bare yaw mode of a suspended mirror in vacuum. [Agafonova et al., Fig. 1 and apparatus description (2026)](https://doi.org/10.1038/s42005-026-02514-w) report 6.72 Hz, Q = 86,000, inertia 3.3 × 10⁻¹³ kg m², 295 K, 4058 s amplitude ring-down, 2.6 μrad equilibrium rms, a minimum torque noise of 1.2 × 10⁻¹⁸ N m/√Hz, and agreement of measured thermal noise with expectations within 10% after rigid-mirror calibration. Their spectrum favors structural damping. Their 780 nm probe uses 10 μW, with a separate 0–4 mW push beam. Both proposed tones avoid the reported excess below 8 Hz and lie below the region of roll contamination. This use of their scale does not attribute our assumed noise floors, phase accuracy, two-tone measurements or holdout to them.

1. Turn off cooling and feedback. Keep the probe and mean push power fixed. Wait for thermalization, verify stability in successive blocks, exclude saturation and check the full transfer functions for auxiliary loops. Calibrate both quadratures with a rigid mirror and an independent angular standard. Record 100 ks each of rigid reference and free yaw. Subtract independently characterized sensing and excess backgrounds in power. Reject uncontrolled correlations or an unresolved thermal spectrum. Taper or remove the strong free resonance with a calibrated filter and bound leakage by injecting a line at resonance through the same processing.
2. Freeze the corrected single-sided **symmetrized** spectrum S per Hz in 0.02 Hz bands centered at 8.4 Hz and 10.08 Hz. Freeze temperature, readout transfer, independent torque calibration, backgrounds, phase and predictions before examining any driven yaw. The first tone is primary. Use the other only for diagnosis. Preserve all predeclared blocks.
3. Apply a calibrated cosine torque of peak F, one tone at a time, monitoring incident and reflected flux, arm and phase independently. Use smooth turn-on, discard transients, and acquire 100 ks live per tone. Measure the sine coefficient Y with the premeasured phase. Separately check torque reversal and half amplitude for linearity. A direct optical or electrical pickup at the drive tone requires a blocked-beam control. An auxiliary thermal force or photothermal phase shift can invalidate the interpretation.

With the convention exp(−iωt), χ is the retarded yaw response to the conjugate torque, and the dissipative part χ″ is positive for positive frequency. Write x = hf/(2 k_B T), ω = 2πf. [Callen and Welton](https://doi.org/10.1103/PhysRev.83.34) and [Saulson](https://doi.org/10.1103/PhysRevD.42.2437) give the basis of the prediction. In this convention

$$
S=2\hbar\coth(x)\chi'',\qquad
Y_{\rm pred}=F S\tanh(x)/(2\hbar),\qquad
W=\oint \tau\,d\theta=\pi F Y.
$$

Thus the classical prediction is Y = FωS/(4 k_B T). For equal torques the work ratio is the ratio of S tanh(x), so a common gain cancels in that ratio. Absolute work uses calibrated angle, torque and thermometer, with no fitted normalization, Q, inertia or constitutive law in the prediction. A loss angle additionally requires the reactive response. A single spectral value cannot fix the static stiffness or the full retarded kernel.

## A causal generator for the forecast

Use a spring in parallel with a positive continuum of Maxwell elements. With r = ω/ω₀ and u = relaxation rate/ω₀ the dynamic stiffness is

$$
D=K_r-I\omega^2+A\int_{0.001}^{1000}\frac{-ir}{u-ir}\,d\ln u = a-i b.
$$

Every relaxation pole is in the lower half-plane. The dimensionless storage contribution is half the log of (1 + 10⁶ r²)/(1 + 10⁻⁶ r²). The loss is arctan(1000r) − arctan(r/1000). Choose A and the positive relaxed stiffness Kᵣ so a vanishes and b = Iω₀²/Q at resonance. This gives approximate structural damping over the band with dispersion and finite cutoffs. The reported Q is used as the local stiffness-to-loss ratio in this approximation. The model predicts 2.63 μrad rms and a weak-damping lifetime of about 4074 s from rounded inputs.

Generate thermal torque power 4 k_B T b x coth(x)/ω, then filter by 1/(a²+b²). Compare the resulting passive prediction against the driven solution Y = F b/(a²+b²). Their agreement is an algebra and normalization check since the generator already uses equilibrium noise. Arb encloses the symmetric band means by 512 interval slices, giving relative bias below 0.008% at each tone. The corresponding bound must be checked independently on real spectra.

| Hz | Thermal angle nrad/√Hz | In-phase μrad | Y nrad | W joule/cycle | Matched viscous Y divided by model Y |
|---|---:|---:|---:|---:|---:|
| 8.40 | 4.391 | −30.22 | 0.6246 | 1.962 × 10⁻²³ | 1.250 |
| 10.08 | 1.804 | −13.60 | 0.1265 | 3.974 × 10⁻²⁴ | 1.500 |

The work ratio is 0.20248. A viscous model sets b = Iω₀ω/Q with constant spring stiffness. Matching resonance and Q alone misses the off-resonance response. Both models obey equilibrium fluctuation–dissipation when paired with their own noise. Doubling the passive power with external random torque while keeping D fixed doubles the inferred Y and leaves the true Y unchanged.

## Backaction and achievable precision

At 8.4 Hz the quantum correction x coth(x) − 1 is 1.56 × 10⁻²⁵. This setup cannot discriminate quantum and classical thermal noise. A quantum detector would need its ordering, gain and imprecision–backaction cross spectrum characterized. With y = θ + n + χτₐ, the measured spectrum includes Sₙ, |χ|² Sₐ and 2 Re(χ Sₐₙ) even for a bath independent of the meter. A rigid mirror alone cannot remove the latter two terms.

For independent coherent beams and perfect reflection, Poisson photon arrivals give single-sided torque power 8h P l²/(λ c) per beam at rms arm l. Assume 0.1 mm effective probe arm, 1 mm ideal push arm and 2 mW mean push. The required peak modulation is 1.499 mW. The nominal arm is the end of the 2 mm mirror. A finite spot requires an inset, an arm above 0.7495 mm and recalibration of power and reflection. The estimated combined recoil is 2.13 × 10⁻²² N m/√Hz, about 2.15 × 10⁻⁸ of thermal **power** at the primary. An ideal uncorrelated unit-efficiency probe has imprecision scale ℏ divided by its torque ASD, here 0.070 nrad/√Hz. Real pointing, intensity, absorption and suspension noise require independent bounds. At 8.4 Hz even a push intensity ASD of 21.8 nW/√Hz would add 1% thermal power. Cross-check by varying optical power and arm, monitoring heating and using out-of-loop sensing.

For passive thermal S, readout power N, recoil angle power B and total P = S + N + B, independent Gaussian Fourier bins give fractional passive uncertainty √[(P² + N²)/(t Δf)]/S and driven uncertainty √(P/t)/Y. Assume effective t Δf = 2000 independent bins after processing and t = 100 ks per acquisition. Recompute with actual effective bandwidth and temporal correlations. Quadrature summation gives the statistical column. The threshold adds three such errors to a first-order sum of absolute systematic allowances. A single common angle gain error enters once in this comparison because passive power uses gain squared and driven angle uses gain once. Separate gain drifts require a larger budget.

| Primary readout nrad/√Hz | Statistical | Threshold with 10% gain and 1 μrad phase | Threshold with 1% gain and 0.1 μrad phase |
|---|---:|---:|---:|
| 1 | 3.28% | 26.6% | 13.2% |
| 10 | 18.9% | 78.5% | 65.1% |

Both columns include 1% torque calibration, 1 K thermometer error, 1% floor-power mismatch, 0.5% band bias allowance, recoil and phase leakage |Re χ/Im χ| times the phase bound. The ten-percent scenario is illustrative. The reported thermal agreement is insufficient to certify a gain bound. The secondary becomes unresolved at the larger floor. These are planning thresholds, with no guaranteed coverage for actual drift or unknown technical backgrounds. Missing bounds, including leakage and nonlinear effects, leave the test inconclusive.

A successful holdout would validate the calibration and total dissipative response of one mechanical coordinate in equilibrium. A gravitational extension needs a separate cross response between two masses, independent identification of the mediator and a static limit. Neither gravity nor the origin of durations and lengths follows from this test. Frequency, laboratory time, wavelength and arm length are supplied externally. A fundamental metric giving the same records remains possible.
