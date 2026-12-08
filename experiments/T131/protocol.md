# T131 · Two successive frequency measurements test the sign of redshift drift

## Observable and controls

After a 20-Julian-year receiver interval, predict the signed velocity-equivalent drift of a narrow spectral line from a fixed comoving emitter. Measure each of three redshifts in both expansion histories. Register the frozen instantaneous-slope forecast cH₀Δt[1−E(z)/(1+z)]. A zero-drift rival and two shape histories share the same local H₀.

## Shared calibration and supplied laws

The local expansion-scale observation is 73.9 ± 3.0 km/s/Mpc from the six-galaxy geometric water-maser analysis of Pesce et al. (2020), with the authors’ 250 km/s peculiar-motion uncertainty and no peculiar-velocity correction. Maser disk and recession-velocity modeling enter this calibration. Only H₀ receives a fitted observational value. Forecasts at the two one-standard-uncertainty scale offsets are retained per channel. Synthetic datasets are generated conditionally at the fitted central value; rows in these datasets share this calibration and are deterministic rather than statistically independent. [Megamaser calibration](https://arxiv.org/abs/2001.09213)

The two prescribed histories have flat (3+1)-dimensional Lorentzian FLRW geometry, ds²=−c²dt²+a²(t)dχ² plus angular directions, observer scale a₀=1, no radiation and E(z)=sqrt[Ωm(1+z)³+1−Ωm]. Use Ωm=0.30 or 1.00 as fixed contrasts. Pressureless matter obeys ρ_m∝a⁻³. The other source, when present, is a cosmological constant. Cosmic time, foliation, homogeneous general-relativistic Friedmann dynamics, adiabatic matter dilution, c, the length and time units and the photon null/redshift law are supplied. H₀ fixes the expansion scale; adopting Newton's G could convert it to density, but none of these tests measures or derives G. Ideal observers are comoving; test emitters and rays have no backreaction. Angular geometry or thin-lens fields used in specific readouts add their own assumptions. B38’s static source coupling has different units and is not carried into this cosmological apparatus.

## Forecast and instrument

The generator integrates the log-scale increments of receiver and source for the finite observation window. Endpoints of the neighboring radial null rays satisfy dt_em/dt_obs=a_em/a_obs. The stored log increments give c[(1+z₂)/(1+z₁)−1] in cm/s; stable exponential differences avoid cancellation for very short fractional Hubble times. A stationary line rest frequency, zero peculiar acceleration and a perfectly stable observer reference are model assumptions.

## Freeze, inclusion and failure rule

All three redshift bins enter and retain their sign. Absolute errors over 0.05 cm/s per 20 years fail. Bound adaptive-resolution differences at 0.0005 cm/s. This is a prospective signal in the named ideal model. No detection of cosmological redshift drift is claimed.

All listed settings are prespecified, with no randomized noise, adaptive case selection or held tuning. Both FLRW histories agree exactly at z=0 on the Hubble expansion rate. Source redshifts, the observer calibration and instrument settings are known to the predictor. Positive beam and lens controls keep their extra changes local to that instrument. First register this code and protocol, then commit predictions.csv from an isolated forecast directory containing only common.py, forecast.py, inputs.json and experiment.txt, before producing scores. The normal/fine ODE tolerances are 2e−9 and 2e−12 relative, with absolute tolerances one hundredth those values.
