# Eleven sectors and measurements

All rows allow a fundamental Lorentzian metric with identical accessible record statistics. The calculation already supplies expansion time, comoving coordinates, calibrated matter scales and apparatus response.

| Sector | Change this LAW | Duration source | Length source | Metric twin |
|---|---|---|---|---|
| Gravity | Rechecked the 52.3 μm force. A tuned single sector can imitate 37 μm | Torque phase records and calibrated dwell | Metric propagator and measured gaps | Yes |
| Vacuum and cosmology | Retuning one slope restores the single-sector pivot. A smooth reservoir fails a field test | Background Friedmann clock | Horizon and Fourier scales | Yes |
| Dark matter | Cosine misalignment is small. Tested cogenesis misses CP and heat budgets | Expansion and decay rates | Phase volume and halo calibration | Yes |
| Clocks | A dimensionless line-gain ratio cancels the two mass scales | Counts and phases need a frequency reference | Momentum calibration | Yes |
| Distance | Susceptibility uncertainty propagated into the force range | Timed instrument response | Calibrated separation and ℏc | Yes |
| QFT | One momentum integral links loss to inverse production. Soft and hard continua challenge pole closure | Retarded rates | Mode and cutoff scales | Yes |
| Gauge and charge | Fixed Yukawa mismatch, real-gluon Ward test and baryon-transfer charges | Collision rates | Calibrated kinematics | Yes |
| Particles and masses | A 65 TeV carrier can heat. A 4 TeV parent can heat the wrong bath | Widths in mass units | Compton conversion | Yes |
| Quantum measurement | Equal number and energy records hide the stimulated occupation. Spin, recoil and Born law unchanged | Counts plus spectral dwell | Detector support | Yes |
| Statistical mechanics | Continuous entropy transfer, separated gas temperatures and late neutrino departures | Expansion and relaxation | Physical density and phase volume | Yes |
| Strong and nuclear | QCD crossings separated. Contact interaction defeats geometric scattering estimate | Weak freeze-out and pion lifetimes | Pion range and scattering length | Yes |

## Two emergence tests

The order of first crossings, phase counts, entropy ratios and relative energy transfers are records. For arbitrary positive scale factors a,b send a duration to a times itself and a length to b times itself. Numerical frequencies scale as 1/a, wave numbers as 1/b, speeds as b/a. The same products give the same measured phases, ratios and force curves versus separation in units of the apparatus. [Lean](Current.lean) verifies the algebra and [Z3](checks.log) exhibits unequal changes. Holding a dimensional speed fixed already identifies the two calibrations. The gain 2KH/m is a dimensionless ratio of rates. It selects no second. Neither order-only timing nor a calibrated spatial distance has been derived from the order.

In particular f²=M mₚ and m_a²=nχ/f² give the **ratio** of the range to a proton Compton ruler, f mₚ/√(nχ), conditional on identifying the scalar mass with the axion mass. The extra input ℏc converts the result to microns. The order of collisions could be read with relational clocks, while metric dynamics or a fundamental temporal evolution with reconstructed positions reproduce this evidence. An entropy arrow fixes no interval unit.

## Laboratory and sky tests

* **Torsion balance.** Measure attractor-synchronous harmonics at several calibrated gaps spanning 45–60 μm, with reversals, Newtonian and electrostatic controls and simultaneous gap metrology. For universal unscreened strength 1/3 test 52.325 μm first. Changing χ^(1/4) from 75 to 76 MeV spans 53.025 to 51.638 μm, about ±1.3%. [Lee Table 11.4](https://hdl.handle.net/1773/45542), [published experiment](https://arxiv.org/abs/2002.11761) and [local interpolation](checks.py) give a central strength improvement of 1.099× on the absolute 95% convention, 1.291× for the positive contour. Covering the susceptibility interval takes 1.144× absolute. These are gains in limit-setting ability for a null result. The minimal two-sector alternative needs 3.529× centrally at 37.00 μm, up to 3.709× across that box. A discovery would require a separate systematic and significance analysis. The [phase rival](single/README.md) limits what one pole identifies.
* **Profile summary.** Log-interpolate the published fitted strength and error at each range. Use ln L(1/3)/L(0) = [μ²−(1/3−μ)²]/(2σ²) at fixed range. At 52.325 μm, μ=.15450, σ=.12533, giving −.258. At 37.00 μm it gives +.850. These are Gaussian reconstructions of tabulated fits. They share data and do not identify evidence for a discovery. The [stellar scenarios](../LAW-0260/spin/squeeze.md) remain separate. The stricter f≥1.5 billion GeV benchmark has only .77% headroom.
* **Solar axions.** At 3.77 meV with E/N=2/3, central visible [matching](https://arxiv.org/abs/1511.02867) gives 9.63×10⁻¹³ GeV⁻¹. The [CAST](https://arxiv.org/abs/2406.16840) 95% limit 5.8×10⁻¹¹ is 60.2× higher. The [BabyIAXO design](https://doi.org/10.1007/JHEP05%282021%29137) target about 1.5×10⁻¹¹ and [IAXO baseline, Fig. 19](https://arxiv.org/pdf/1904.09155#page=62) roughly 4×10⁻¹² at low mass leave gaps of about 16× and 4×. The latter is a visual estimate. Both are projections with a Primakoff signal assumption. The isotope and spin comparisons remain [as before](../LAW-0260/joint.md).
* **Light relics.** [ACT DR6 with external abundances](https://arxiv.org/abs/2503.14454) gives N_eff=2.89±.11. Conditional on free streaming and treating the shift as pure radiation, the summary log likelihood relative to 3.044 is −[(.154+Δ)²−.154²]/(2×.11²). At the separate-temperature single h=0, paired 60 and paired 90 cases it gives −.763, −.908 and −1.033. Unit signal to noise on the single increment requires about 2.14× more precision. Separately the [LBT helium combination](https://doi.org/10.3847/1538-4357/ae879c) quotes ΔNν≤.125 for Nν≥3 at 95%. Its Nν convention differs. Never multiply these summaries. Mirror photons coupled to mirror baryons need a different perturbation likelihood.
* **Clusters.** The [contact scan](portal/README.md) gives .000041 to 1.04 cm²/g at 1900 km/s. This straddles a [model-dependent .35 cm²/g upper limit](https://arxiv.org/abs/2006.12515). Conditional on the .288 example the scale gap is about 1.2×. A halo fit would require velocity averaging and a composition model. These are synthetic examples.

## Through the two QCD crossings

Use [high-temperature energy fractions](split.log) after source depletion and propagate separate entropies with the [thermal equation of state and weak transfer](entropy/README.md). The matching of two separately conserved radiation baths assumes high-temperature degrees of freedom at the endpoint. Test finite-temperature alternatives. No reservoir or scalar distribution is reinitialized during heating or inverse transfer. There is still an approximation at the end of plasma exchange. A fully coupled QCD equation of state during heating and cooling and full nucleosynthesis remain open.

| Case, all 60 TeV unless labeled | Common gas | Separate gas | Endpoint and gas stress span |
|---|---:|---:|---:|
|Single h=0|.05419|.05138|.05138–.05769|
|Paired h=1|.05982|.05977|.05907–.06133|
|Paired h=1, 90 TeV|.06678|.06672|.06589–.06838|

[Late log](checks.log). The span includes assigning the same ratios at the run's final visible temperature or at 50 GeV. This tests alternative thermal histories, without weights or joint confidence. It omits the much larger uncertainty from the initial reservoir, spectra and phase opacity. At 60 TeV with separate temperatures, the copy reaches 155 MeV while visible matter is at 497 MeV. When the visible sector reaches 155 MeV the copy is at 46.0 MeV. Mirror neutrinos depart near 5.96 MeV compared with 2.30 MeV. This assumes a duplicate light spectrum. The modified pion masses of the portal example require fresh thermodynamics.

**Rounding correction to B #559.** For one decoupled relativistic real boson with standard entropy and instantaneous neutrino separation the coefficient is (4/7)(10.75/106.75)^(4/3) = .02677211768. Arb certifies a lower bound .02677 times (T_a/T)⁴ if all other contributions are nonnegative. The rounded .0268 is too high for a strict lower bound. Extra high-temperature species, axion dilution, late masses or different reheating change the premises. The updated weak treatment uses a different coefficient.
