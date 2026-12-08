# G193 · A transverse ruler tests beam focusing independently of clock timing

## Observable and controls

At each fixed initial redshift a projected proper 50 kpc source ruler subtends an angle at the observer. Predict that angle without using a clock reading or a light round trip. Both the usual filled beam and a shear-free, matter-depleted pencil expand in the same background. Compare them to test whether clocks alone identify the light bundle’s cross section.

## Shared calibration and supplied laws

The local expansion-scale observation is 73.9 ± 3.0 km/s/Mpc from the six-galaxy geometric water-maser analysis of Pesce et al. (2020), with the authors’ 250 km/s peculiar-motion uncertainty and no peculiar-velocity correction. Maser disk and recession-velocity modeling enter this calibration. Only H₀ receives a fitted observational value. Forecasts at the two one-standard-uncertainty scale offsets are retained per channel. Synthetic datasets are generated conditionally at the fitted central value; rows in these datasets share this calibration and are deterministic rather than statistically independent. [Megamaser calibration](https://arxiv.org/abs/2001.09213)

The two prescribed histories have flat (3+1)-dimensional Lorentzian FLRW geometry, ds²=−c²dt²+a²(t)dχ² plus angular directions, observer scale a₀=1, no radiation and E(z)=sqrt[Ωm(1+z)³+1−Ωm]. Use Ωm=0.30 or 1.00 as fixed contrasts. Pressureless matter obeys ρ_m∝a⁻³. The other source, when present, is a cosmological constant. Cosmic time, foliation, homogeneous general-relativistic Friedmann dynamics, adiabatic matter dilution, c, the length and time units and the photon null/redshift law are supplied. H₀ fixes the expansion scale; adopting Newton's G could convert it to density, but none of these tests measures or derives G. Ideal observers are comoving; test emitters and rays have no backreaction. Angular geometry or thin-lens fields used in specific readouts add their own assumptions. B38’s static source coupling has different units and is not carried into this cosmological apparatus.

## Forecast and instrument

For α=1 in flat FLRW, D_A=c∫dz/E(z)/[H₀(1+z)]. For an α=0 shear-free beam, D_A=(c/H₀)∫ dz/[(1+z)²E(z)]. The evaluator independently solves the Sachs/Dyer–Roeder second-order optical equation D''+[2/(1+z)+E'/E]D'+(3αΩm/2)(1+z)D/E²=0, with D(0)=0 and D'(0)=c/H₀. Measured angle is proper rod size divided by D_A in the small-angle limit. The filled homogeneous and idealized empty pencil are different optical fixtures. The latter is a phenomenological focusing approximation without an exact clumpy spacetime solution, magnification selection, shear or mass-compensating surroundings.

## Freeze, inclusion and failure rule

All three source planes enter each world. Fail for a fractional angular error >0.002 (0.2%); finer/coarser integration differences must be <0.00002 fractional. Rod size is an explicitly imported physical standard. Its inferred angular distance is independent of the event-clock readout, though both inherit the scale H₀ and assumed geometry.

All listed settings are prespecified, with no randomized noise, adaptive case selection or held tuning. Both FLRW histories agree exactly at z=0 on the Hubble expansion rate. Source redshifts, the observer calibration and instrument settings are known to the predictor. Positive beam and lens controls keep their extra changes local to that instrument. First register this code and protocol, then commit predictions.csv from an isolated forecast directory containing only common.py, forecast.py, inputs.json and experiment.txt, before producing scores. The normal/fine ODE tolerances are 2e−9 and 2e−12 relative, with absolute tolerances one hundredth those values.
