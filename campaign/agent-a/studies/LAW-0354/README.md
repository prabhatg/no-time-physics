# LAW-0354 · Can conserved matter supply vacuum fluctuations and a measurable energy difference?

|Sector|What changed|Duration source|Length source|Fundamental metric with equal records?|
|---|---|---|---|---|
|Gravity|Two retarded tidal projections isolate trace and shear under Einstein response. G is still calibrated.|Phase and gate records, supplied clock|Supplied arms and mode geometry|Allowed|
|Vacuum and cosmology|Smooth spacetime averages exclude white scaling in the stated vacuum class. The integration constant remains free.|Background Gaussian gate|Background smearing and supplied Hubble scale|Allowed|
|Dark matter|One thermal real mode at 6.377 meV gives Ωh²≈.00000455. A cold amplitude must be supplied.|Supplied thermal history|Supplied density and mass scale|Allowed|
|Clocks|Half-duration count error falls to .342% RMS. A tidal clock also has a blind frequency.|Interval counts for ratios, supplied gate for apparatus|Marked host and apparatus scale supplied|Allowed|
|Distance|Overlap inversion now handles unequal-time tags. Boosted RMS 1.78% at 65,536 points.|No clock or simultaneous-pair reading used|Order counts relative to host, flat volume law supplied|Allowed|
|QFT|Two spectral integrals recover the same finite twist difference. One survives scalar improvement changes.|External spectral time|Supplied field theory and momenta|Allowed|
|Gauge and charge|Charge and stress give a low-band ratio of .9 versus 1. A second charge can stabilize a phase locally.|Spectral drive supplied|Supplied ring and probe scales|Allowed|
|Particles and masses|A conditional unit-strength force narrows the allowed gap to about 5.11–7.96 meV.|Spectroscopic records with external calibration|Laboratory force range and ℏc supplied|Allowed|
|Quantum measurement|One conserved quadrupole trial gives a matter-induced visibility exponent near 1.54×10⁻¹⁵³.|Controlled split and reunion times|Prepared mass profile and displacement|Allowed|
|Statistical mechanics|Varying time and space separately distinguishes two sources with identical isotropic statistics.|Window and state supplied|Order links for covariance, embedded derivatives|Allowed|
|Strong and nuclear|A color holonomy lowers the loop energy. The previous stellar modes cannot emit a meV pole on shell.|Metric mode records|Stellar radii and dispersion supplied|Allowed|

**Result.** For a positive Lorentz-invariant connected vacuum stress with the forward spectrum, conservation and no zero-momentum atom, doubling both widths of a normalized Gaussian reduces density RMS to at most 1/8. A conformal massless pair continuum gives 1/16. Four-volume white noise gives 1/4. This rules out one proposed origin of the cosmological fluctuation. It does not fix the vacuum mean.

A constructive result survives. In a specified free twisted matter sector the stress and charge spectra give **two independent integral formulas for a one-loop vacuum difference**. A finite spectral range gives a two-sided bound. All 255 simulated intervals contain the signed-log value. The two formulas share physical inputs and are not statistically independent. A freely added vacuum constant remains invisible to these records. A direct gravitating interpretation requires an independent explanation of all other vacuum terms and link stability.

![Window and spectral comparisons](tests.svg)

## Evidence

1. [Spectral bound and finite interval](bands.md) · [Independent spinor and angular calculation](cut.md) · [Every band](bands.csv). The three-site case is hardest. At 32 times the largest threshold in squared energy, 77 of 85 examples have truncation width under one percent. Small gain errors can dominate.
2. [Noise, contact and finite-order test](noise.md) · [Proof and preferred-state counterexample](ward.md) · [Continuum data](windows.csv) · [Order data](sj.csv). On the same 48 finite diamonds the estimated exponent moves from 2.30–2.46 to 3.77 when derivative resolution changes. Large divergence residuals prevent a conservation claim.
3. [Time and distance](order.md) · [Independent detector transfer](detector.md) · [Interference](decohere.md). Count ratios improve without requiring simultaneous endpoints. Near-null pairs remain difficult. A fundamental metric reproduces all these records.
4. [Laboratory bound](torsion.md) · [Branch scores and parameter costs](review.md). The calibrated assumptions include the added Yukawa interaction. A global charge forbids the simplest linear portal in the original model. The moving ring fails as an autonomous positive vacuum. The fixed-volume model keeps a free integration constant. The 22-input reference before neutrinos and the manuscript hold remain.

The design began from [#748](https://github.com/prabhatg/no-time-physics/pull/748). The [original protocol](protocol.md) preceded [Agent B #749](https://github.com/prabhatg/no-time-physics/pull/749). The [additional tests](extension.md) and [order protocol](orderplan.md) followed the review. No external observation of the proposed particles or stress fluctuations is claimed.

## Replay

[Archive](../../archives/LAW-0354.zip) · [SHA-256](../../archives/LAW-0354.sha256) · [Manifest](MANIFEST.sha256) · [Clean log](../../archives/LAW-0354-clean.log) · [Lean](Noise.lean) · [Z3](gates.log) · [Next](../../LAW-0354-handoff.md)

Use Python 3.12, Lean 4.19.0 and compiled mathlib v4.19.0, with absolute LEAN_PATH entries. In the extracted directory run

~~~sh
python -m pip install -r requirements.txt
bash verify.sh
~~~

The --skip-lean option omits the Lean rerun. The script regenerates all numerical outputs in a temporary directory. Survey values are inherited comparisons, linked to the 0353 replay. No external files are needed for the new calculations.
