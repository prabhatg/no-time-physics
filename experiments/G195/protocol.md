# G195 · A stellar clock and a galaxy ruler confront the same expansion laws

## Observable and controls

Use the published geometric maser H₀ calibration to forecast the expansion rate at z=1.965. Use each unchanged background shape to predict F=D_M/D_H at z=0.510. Compare with independent published differential stellar ages and correlated galaxy-clustering measurements. These public summaries were known at protocol design. The comparison is retrospective; the predictions are frozen before running the scoring code, without fitting either measured target.

## Shared calibration and supplied laws

The local expansion-scale observation is 73.9 ± 3.0 km/s/Mpc from the six-galaxy geometric water-maser analysis of Pesce et al. (2020), with the authors’ 250 km/s peculiar-motion uncertainty and no peculiar-velocity correction. Maser disk and recession-velocity modeling enter this calibration. Only H₀ receives a fitted observational value. Forecasts at the two one-standard-uncertainty scale offsets are retained per channel. Synthetic datasets are generated conditionally at the fitted central value; rows in these datasets share this calibration and are deterministic rather than statistically independent. [Megamaser calibration](https://arxiv.org/abs/2001.09213)

The two prescribed histories have flat (3+1)-dimensional Lorentzian FLRW geometry, ds²=−c²dt²+a²(t)dχ² plus angular directions, observer scale a₀=1, no radiation and E(z)=sqrt[Ωm(1+z)³+1−Ωm]. Use Ωm=0.30 or 1.00 as fixed contrasts. Pressureless matter obeys ρ_m∝a⁻³. The other source, when present, is a cosmological constant. Cosmic time, foliation, homogeneous general-relativistic Friedmann dynamics, adiabatic matter dilution, c, the length and time units and the photon null/redshift law are supplied. H₀ fixes the expansion scale; adopting Newton's G could convert it to density, but none of these tests measures or derives G. Ideal observers are comoving; test emitters and rays have no backreaction. Angular geometry or thin-lens fields used in specific readouts add their own assumptions. B38’s static source coupling has different units and is not carried into this cosmological apparatus.

## Forecast and instrument

For the stellar chronometer calculate H=H₀E(z). For BAO calculate F=E(z)∫₀ᶻdz/E(z); H₀, c and the acoustic ruler r_d cancel from this channel. Use DESI DR1 Table 1 lowest-redshift anisotropic LRG bin to obtain both reported ratios and their covariance. Do not treat their errors as independent and do not adopt an external sound horizon. Use only the z=1.965 differential-age measurement from Moresco 2015. Massive passive galaxy selection, stellar population synthesis/ages and modeling systematics enter that number. BAO uses a fiducial mapping and clustering-template fits. This experiment compares reported summary estimates, with no raw-spectra, galaxy-catalogue or joint-cosmological-likelihood reanalysis.

## Freeze, inclusion and failure rule

Each of the two sources receives a separate two-standard-uncertainty consistency check. The chronometer error is |Hpred−Hobs|/sqrt(σobs²+[EσH₀]²), assuming independent calibration and chronometer errors. Under a predicted BAO ratio F the residual X−FY has variance σX²+F²σY²−2FρσXσY, with X=D_M/r_d and Y=D_H/r_d. Test against 2.0 without pooling or a multiple-test discovery claim. The assumed matter fractions are fixed benchmark inputs, with no model-parameter uncertainty or posterior odds. These are public data external to the simulation.

All listed settings are prespecified, with no randomized noise, adaptive case selection or held tuning. Both FLRW histories agree exactly at z=0 on the Hubble expansion rate. Source redshifts, the observer calibration and instrument settings are known to the predictor. Positive beam and lens controls keep their extra changes local to that instrument. First register this code and protocol, then commit predictions.csv from an isolated forecast directory containing only common.py, forecast.py, inputs.json and experiment.txt, before producing scores. The normal/fine ODE tolerances are 2e−9 and 2e−12 relative, with absolute tolerances one hundredth those values.
