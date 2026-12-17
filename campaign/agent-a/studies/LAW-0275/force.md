# Laboratory decision and particle scope

**Use U as the gravitational reference. Keep the axion identification in A as an optional, separately testable module.** A and U tie on distances. The [LAW-0274 profile summary](../LAW-0274/force/README.md) gives a fixed-force likelihood ratio of .772 relative to Newton. Its approximate detector fits failed calibration. None is a detection. The force treatment assumes a universal unscreened mass eigenstate. The axion interpretation also requires independent CP physics. A carries at least 30 non-distance inputs across conditional modules, including threshold and contact choices. It has no demonstrated point that solves the relic and gauge constraints jointly.

We deferred asymptotic safety. Trace-free gravity does not specify a fixed point, relevant directions, gravity corrections to Yukawa and quartic flows, or matching to low-energy pole masses. Without specifying and checking that extra dynamics, the measured Higgs and top masses remain inputs. No Higgs prediction, nucleon binding shift or ultraviolet gauge unification is inferred from these distances.

## Minimum data release for a fixed-range decision

Set λ=52.324661432 μm. Use the convention U(r)=−Gm₁m₂[1+α exp(−r/λ)]/r, so α>0 is attractive. The two tests are α=0 and +1/3. Preserve both signs of measured torque. Publish machine-readable tables with units and a script that evaluates

    −2 ln L(α,ν) = (y−N(ν)−α Y(λ,ν)−b(ν))ᵀ C(ν)⁻¹ (y−N(ν)−α Y(λ,ν)−b(ν))
                    + ln det C(ν) + penalty(ν) + constant

or the actual non-Gaussian likelihood. Use the same dataset, masks, calibration data and nuisance space at both points. Provide the profiled curve for signed α, its unconstrained minimum, profiled nuisance solutions, −2 ln L at 0 and 1/3 with a common additive reference, and any physical prior or clipping separately. The resulting log LR is −½ times their difference, fixed model minus Newton. An absolute endpoint or a one-sided published limit loses this information.

* **Per setting** supply run ID, time block, apparatus version, nominal and fitted gap with common zero, offset and tilt coordinates, rotation reference and sign, harmonic and phase convention, raw and demodulated in-phase and quadrature torque, integration window, exposure, cuts, drift subtraction, quality flags, excluded or silent runs, response gain and covariance. Include null and calibration channels with the same keys.
* **Templates** supply signed Newton N and unit-strength Y at the exact λ in the measurement basis, separately for each mass layer and compensator. Include finite geometry, shield, density and material maps, machining tolerances, relative angles, transfer function, finite sampling, gap derivatives and nonlinear interpolation or executable templates as nuisances move. Supply endpoint templates and calibration profiles at 50 and 56 μm where available.
* **Constraints** give statistical covariance across runs, settings, quadratures and harmonics, the gap and alignment calibration records, correlated nuisance priors or auxiliary likelihoods, thermal and seismic background, electrostatics, magnetic coupling, drift, gain, scale, masks, frequency and phase calibration. Distinguish independent uncertainties from shared offsets and identify any already marginalized in C.
* **Eöt-Wash** retain the 120, 18 and 54 harmonic channels at each of the 95 transcribed settings and the actual inclusion mask, attractor disk registration, hole metrology, pendulum transfer and calibration source. Reproduce the Newton fit and adjacent fixed-range knots before scoring the requested mass.
* **HUST** provide the signed compensated residual and raw source and compensator templates for each of the nominal 210, 230, 295 and 1095 μm settings, reference quadrature, source modulation and gap calibration, subtraction filters and common nuisance correlations. Preserve the actual effective separations. Check against [Tan et al.](https://doi.org/10.1103/PhysRevLett.124.051301) at their published settings.
* Combine the two profile tests only after accounting for shared priors and definitions. Pair with a separate mass scan at 3.7712 meV and measure mλ/(ℏc) with independent standards.

B's .60550 versus .60549 replay difference now rounds to .6055. The parent raw summary, manifest, ZIP and clean replay log were regenerated together on this branch. The historical commit remains accessible. The underlying fit and stored measurements are unchanged.
