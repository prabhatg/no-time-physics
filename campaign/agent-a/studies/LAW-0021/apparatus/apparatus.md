# Spin apparatus for LAW-0021

The apparatus integrates the frequency a rapidly mixed particle samples in a curved magnetic field, then issues individual Ramsey measurements on that energy shell. The height survey and field-meter data used by the predictor come from separate calibrations. This acquisition produces synthetic spin readings only.

The cylindrical trap has height 0.12 m and radius 0.06 m. In coordinates divided by trap height, the longitudinal field shim in neutron phase units is Lz + K(z² − r²/2) and the radial component is −Lr/2 − Kzr. The static field is 50 μT along +z. L and K denote the signed shim settings, with |L| = 0.6 or |K| = 4 applied independently. Multiplication by the supplied gyro magnitude 1.832×10⁸ rad s⁻¹ T⁻¹ and a 40 s reference gate converts field to neutron phase. The simulator averages the full field magnitude minus the bias magnitude. Hg precesses by 0.26 of the neutron field increment in the adopted analyzer orientation.

Neutron energies remain constant through each individual hold. At a given height the momentum shell has phase-space volume proportional to the square root of the local kinetic energy. The probability density of height therefore scales as the square root of the remaining height to the turning point. A single-shell ensemble turns at H/2. In the mixed ensemble each issue independently receives H/4 or 3H/4 with equal probability. Hg samples the uniform volume. Circular area is uniform for all three ensembles. Deterministic integration uses a tensor product of 40-point Gauss–Legendre quadratures and checks convergence against 20 points. This implements the ideal rapid-mixing limit. Finite collision times, gravitational recovery of dropped particles, spin flips, wall losses and laboratory field drifts have no dynamics in this model.

Each independently prepared X or Y spin returns a positive, negative, or missing electrical record. Analyzer zeros are +0.08 rad for neutrons and −0.03 rad for Hg. Efficiencies are 0.970 and 0.985 respectively and contrasts 0.92 and 0.95. Projection and readout acceptance use independent variates. Every one of 500,000 issues per channel counts, including missing records. All 15 million electrical records are preserved in issued.npz. Each byte packs four issued cells in chronological order starting with the low two bits. Codes 0, 1 and 2 mean positive, negative and missing.

For replay, place the apparatus scripts and apparatus-freeze.json together. The disclosed seed file must decode to the 16 bytes committed before scoring. Run the following commands with a fresh output directory.

```sh
python acquire.py --seed held-seed.hex --output replay
python audit_ledger.py replay
```

The generator uses NumPy PCG64 and samples uniform variates directly. The ledger auditor only reads the packed records and outcome totals. Neither program reads the candidate's forecast.
