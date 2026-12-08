# G194 · Two indistinguishable image pairs can predict different transient arrival delays

## Observable and controls

Measure two signed angular image locations of a variable point source and predict the delay between repeat appearances of the same emission event. Each source and lens is comoving. Three lens/source redshift pairs are locked in inputs.json. Compare an isolated singular isothermal thin lens to its positive uniform-convergence mass-sheet transform λ=0.78, with source coordinate λβ. Both produce the same image positions.

## Shared calibration and supplied laws

The local expansion-scale observation is 73.9 ± 3.0 km/s/Mpc from the six-galaxy geometric water-maser analysis of Pesce et al. (2020), with the authors’ 250 km/s peculiar-motion uncertainty and no peculiar-velocity correction. Maser disk and recession-velocity modeling enter this calibration. Only H₀ receives a fitted observational value. Forecasts at the two one-standard-uncertainty scale offsets are retained per channel. Synthetic datasets are generated conditionally at the fitted central value; rows in these datasets share this calibration and are deterministic rather than statistically independent. [Megamaser calibration](https://arxiv.org/abs/2001.09213)

The two prescribed histories have flat (3+1)-dimensional Lorentzian FLRW geometry, ds²=−c²dt²+a²(t)dχ² plus angular directions, observer scale a₀=1, no radiation and E(z)=sqrt[Ωm(1+z)³+1−Ωm]. Use Ωm=0.30 or 1.00 as fixed contrasts. Pressureless matter obeys ρ_m∝a⁻³. The other source, when present, is a cosmological constant. Cosmic time, foliation, homogeneous general-relativistic Friedmann dynamics, adiabatic matter dilution, c, the length and time units and the photon null/redshift law are supplied. H₀ fixes the expansion scale; adopting Newton's G could convert it to density, but none of these tests measures or derives G. Ideal observers are comoving; test emitters and rays have no backreaction. Angular geometry or thin-lens fields used in specific readouts add their own assumptions. B38’s static source coupling has different units and is not carried into this cosmological apparatus.

## Forecast and instrument

Images obey θ−α(θ)=β. The baseline deflection is θ_E sign(θ), with θ_E=1.2 arcsec and β/θ_E=0.22. The transformed deflection is λθ_E sign(θ)+(1−λ)θ. Both worlds use the dust+Λ background. For flat geometry D_Δt=χ_l χ_s/(χ_s−χ_l). The forecaster predicts a negative-parity-minus-positive-parity delay of (D_Δt/c)·2θ_Eβ, multiplied by λ in the transformed model. The evaluator independently evolves null paths to compute χ; solves signed positions and integrates the local deflection to reconstruct each Fermat potential. The gravitational lens is externally specified, static during the delay and thin. The background expands; the radial mass distribution is not inferred from H₀.

## Freeze, inclusion and failure rule

All three signed delay readings enter in each lens world. A prediction fails above 0.002 fractional error; bound resolution variation at 0.00002 fractional. The external sheet and rescaled source preserve the calibration and both image positions by construction. The same frozen matter-only background is a separate candidate. Time delays use days and image positions use arcseconds.

All listed settings are prespecified, with no randomized noise, adaptive case selection or held tuning. Both FLRW histories agree exactly at z=0 on the Hubble expansion rate. Source redshifts, the observer calibration and instrument settings are known to the predictor. Positive beam and lens controls keep their extra changes local to that instrument. First register this code and protocol, then commit predictions.csv from an isolated forecast directory containing only common.py, forecast.py, inputs.json and experiment.txt, before producing scores. The normal/fine ODE tolerances are 2e−9 and 2e−12 relative, with absolute tolerances one hundredth those values.
