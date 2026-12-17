# One mass measured in two different ways

[Calculation](joint.py) · [Results](joint.log) · [Thermal source](thermal/README.md) · [Instrument](readout/README.md)

## Prediction conditional on one scalar

In the minimal metric repair the Yukawa addition to Newton's point potential is α exp(−r/λ), where α=1/3 and λ=ℏc/m with m expressed as a rest energy. The line frequency satisfies hν=m+E_kin. At fixed universal coupling, mass is the only shape parameter of this extra force. A common mass requires (hν−E_kin)λ=ℏc. Thus the two probes can test a relation even if one was used to fit the mass. A free screening length, unknown transduction frequency or unidentified line removes that test.

| Hypothesis | Range | Frequency | Trial kinetic width | Extra pressure at 20 μm |
|---|---:|---:|---:|---:|
| Benchmark 20 meV | 9.86635 μm | 4.83598 THz | 2.418 MHz | 3.851×10⁻¹³ Pa |
| Smooth crossover fit 5.43157 meV | 36.32961 μm | 1.31335 THz | .657 MHz | 5.434×10⁻¹² Pa |

The pressure difference uses parallel infinite slabs 20 μm thick, detector density 19000 kg/m³, source contrast 15000 kg/m³. Integrating the Yukawa force gives 2πGαρΔρ λ² exp(−d/λ)(1−exp(−20 μm/λ))². This is a separate idealized geometry, without the parent backing-depth correction. Use alternating density sectors with the same surface coating, fixed separation monitors, a modulated source, empty harmonics and larger separations to test electrostatic and level-dependent disturbances. The leading comparison should fit the full gap dependence. The high-mass test needs smaller gaps than those sampled by the historical apparatus. Do not treat a point-source enhancement as a slab signal.

## What the data determine

Use the [95 historical runs](thermal/runs.csv), [mask construction and provenance](../LAW-0239/lab/README.md) from the Lee thesis and [published experiment](https://arxiv.org/pdf/2002.11761#page=4). Three harmonic gains are free and errors are treated as independent. Fit the gains to X=N+αY(m), with N Newtonian and Y the integrated template. For derivatives of the mean in each harmonic, divide by the quoted standard errors and project perpendicular to X/error. Let the resulting columns for α and log m be U,V. Then

    I_α=U·U,     I_log m|α=V·V,     I_log m profiled=V·V−(U·V)²/(U·U).

For log λ the derivative changes sign and the scalar information is the same. Divide by λ² for information in inverse square micrometres. Two derivative steps agree and a direct four-column projection checks profiling. The following are local plug-in designs with fitted gains. The [thermal study](thermal/sensitivity.log) uses the same data, so its information cannot be added a second time.

| m in meV | I_α | I_log λ fixed α | I_log λ free α | Approximate sensitivity increase for 5σ at α=1/3 |
|---|---:|---:|---:|---:|
| 20 | 2.625×10⁻⁶ | 2.108×10⁻⁵ | 6.529×10⁻⁸ | 9259 |
| 5.43157 | 7.294 | 9.699 | .1247 | 5.55 |

The last column is 5/(α√I_α) at known range in this design. It assumes uniform scaling of the statistical precision. This differs from reading an exclusion contour. The published 95% unit-strength range is 38.6 μm. The earlier [20 meV diagnostic](../LAW-0242/phase.md) found a Δχ²=3.84 crossing at strength about 2635 relative to Newton, roughly 7900 times 1/3. Neither estimate establishes a discovery or an updated world limit. The conditional fitted mass improves χ² by only 2.45 relative to Newton. Systematic uncertainties, a shared gap shift, calibration, parameter search and the assumed cosmology matter.

## Combining a line with a force

Take a Gaussian calorimetric response of fixed rms σ=6.4405 meV and ideal 13 meV cut, explicitly transferred from a [photon sensor](https://arxiv.org/abs/2607.19319). Let z=(cut−m)/σ, p=1−Φ(z) and φ the standard normal density. With a Poisson mean N before the cut and a floating amplitude, the profiled centroid information for log m is

    I_E=N(m/σ)²[p+zφ(z)−φ(z)²/p].

This is the second moment of the score after removing its conditional mean. At 20 meV it gives 5.4441 per pre-cut primary. Divide by 400 for I_m per meV². With a known calibration but an independent log-range fit, the information for a **common** log mass is I_E+I_G. For **testing** the log product against zero with the common value unknown it is I_E I_G/(I_E+I_G). The latter is controlled by the weaker measurement. [Lean](Crystal.lean) checks the weighted contrast identity.

| Conditional one kg year at 20 meV | I_E | I_G fixed α | Common | Contrast | No tag probability |
|---|---:|---:|---:|---:|---:|
| Ideal parent strength | .027635 | 2.108×10⁻⁵ | .027656 | 2.106×10⁻⁵ | .995637 |
| Loaded, tuned line | 1.879×10⁻⁷ | 2.108×10⁻⁵ | 2.126×10⁻⁵ | 1.863×10⁻⁷ | .999999970 |

This combines a historical force design and a synthetic, background-free forecast. No shared mass was observed. At these expected counts a Fisher scale is a poor description of a typical realization. The earlier 13 meV threshold is above the thermal fit's central energy. No measured sensitivity to a 5.43 meV phonon is inferred by extrapolating a Gaussian tail. A free line gain or unknown bath can erase information. Compare [finite backgrounds, filters, trigger and erasure](readout/README.md).

## What to prioritize over a decade

First test the 36 μm hypothesis with a force scan. A several-fold improvement on this particular design is a plausible experimental goal, conditional on gap, shielding and noise control. The [thermal calculation](thermal/README.md) is an inverse mass fit to a published Standard Model crossover with no incoming free oscillation. It assumes subsequent survival and no significant later production or dilution. A null excluding α=1/3 throughout the mass range supported by a defensible thermal error model would rule out that specific history. The illustrated 5.36–5.54 meV variation is not a confidence interval. At 20 meV the tested crossover supplies only about .039% of the target, so the full local-halo benchmark would require another production contribution or different initial data.

Independent controlled-strain diffraction, phonon dispersion, heater calibration and transfer measurements can already falsify material assumptions. No demonstrated path reaches the specified direct tag, free-arm or neutron signal in ten years. The common clock and composition nulls can be challenged by a positive differential observation after eliminating systematic and finite-device alternatives. Their nulls alone cannot confirm the universal model.
