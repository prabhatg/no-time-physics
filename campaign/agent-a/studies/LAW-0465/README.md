|Sector|Change and test that could fail|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|Only test fields. Check self-gravity with compactness 2GM/R before extrapolation.|Supplied lapse|Supplied metric|
|Vacuum and cosmology|Expansion changes the amplified scale. Vary the expansion rate at the same density.|Supplied Hubble history|Scale factor supplied|
|Dark matter|One fastest wavelength lacks energy for its isolated ball. Measure the distribution after separation.|Breakup assumed at a phase optimum|Fourier wavelength on a metric|
|Clocks|Count internal radians. Change the mass scale while holding dimensionless records fixed.|Phase counted, duration calibrated|Same local sample|
|Distance|Compare charge radius with independently measured fringe spacing. Vary surface energy.|Common endpoint required|Ratio derived, length unit supplied|
|QFT|Sextic effective field. Check the whole unstable band and quantum corrections.|Mode phase|Gradient coefficient supplied|
|Gauge and charge|Global shift conserves signed charge. Switch on a charge leak and measure loss.|Current across timed slices|Integration volume supplied|
|Particles and masses|Bulk binding survives. Measure finite charge costs and any lighter channel.|Free mass frequency supplied|Wall profile solved in inverse mass units|
|Quantum measurement|Traveling seeds fix two quadratures. Reverse the launch and calibrate imaging loss.|External gate|Optical calibration|
|Statistical mechanics|Matched spectra give different clumping. Repeat over an ensemble of phases.|Prepared snapshot|Fixed box and filter|
|Strong and nuclear|No colored charge or strong CP mechanism. Check independent quark phase shifts as in 0456.|No QCD clock derived|No confinement length derived|

# LAW-0465 · Can the rotation that binds a particle also make the dark matter?

The object is a **Coleman Q-ball**, a drop of a charged field held together by its own interactions. Condensate fragmentation into dark matter has precedents. Our conjecture concerns what fixes its size. Suppose all dark matter forms from the relative rotation of LAW-0456. Let the rotation choose its own breakup point by maximizing amplification per radian. Give each fastest wavelength cube one isolated ball and let radiation carry off the surplus energy. **There is a deficit.** Even a perfectly efficient conversion cannot pay for that surface.

![Charge and energy at the same endpoint](response.svg)

**The constructive result** is a potential way to pay the cost. The longer wave has more time to grow as the instability opens. At the same endpoint in a slow radiation background, the mode with the largest accumulated exponent has enough charge per cube to pay for a surface. This is a conditional linear calculation. Three-dimensional evolution shows why a charge per cube is insufficient to specify an actual population.

|Quantity at squared amplitude 0.381966|Instantaneous|Integrated, radiation|
|---|---:|---:|
|Charge per wavelength cube|568.075|1,277.456|
|Minimum on the calculated isolated branch|974.183|974.183|
|Available energy per charge|1.097986|1.097986|
|Resting ball cost per charge|1.119082|1.088835|
|Remaining energy per charge|−0.021096|+0.009151|

[Prior commitments](gate.md) · [Scale, model and energy bound](formation.md) · [Expansion, wave selection and nonlinear test](history.md) · [Two-mode laboratory protocol](bench.md) · [Agent B, literature and adversarial review](review.md)

## What the rotation does and does not determine

One action ties together the stress, conserved charge, binding energy and spectrum of growing waves. Its mass and field scales and the primordial charge remain free. **Stop before observational scoring.** There is no derived mass function, age-long survival test, fit to dark matter data or Bayes factor against CDM. Neither a tie nor an exclusion of Q-ball dark matter follows. The new laboratory prediction is a reversal of which wavelength wins when a ramp takes 30 rather than 10 milliseconds at the specified settings. It tests the linear dynamical mechanism in an analogue.

A counter can read phase advance without learning its duration. Scaling both microscopic energies by the same factor preserves all the dimensionless internal records while inversely scaling periods and radii. Separately, models with identical growing waves can have different wall energies. Expansion, the spatial gradient and the clock used to prepare the fields are inputs. A fundamental metric remains possible **in every row**. No time or distance likelihood gain. No arrow follows from reversible evolution alone.

## Reproduce

Use the [ZIP](../../archives/LAW-0465.zip) and [SHA-256](../../archives/LAW-0465.sha256) or this directory. In a Python 3.12 environment install the packages in requirements.txt. Run **bash verify.sh --skip-lean** for the manifest, Z3, numeric checks and figure. In a Lean/Mathlib v4.19.0 environment use **lake env bash /absolute/path/to/verify.sh** for both checks. The 3D runs dominate runtime. [Clean replay](../../archives/LAW-0465-clean.log) and [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51497233969). The prior-law search needs a checkout with earlier studies. Relative project links assume that checkout.

[Work.lean](Work.lean) checks 25 statements, including the growth optimum, bulk mass-radius implication, conditional binding and integrated peak bound. [Work.log](Work.log) lists axiom dependencies. [solver.py](solver.py) gives 13 unsatisfiable challenges and 3 satisfiable examples, zero unknowns. The proofs concern algebra and explicit inequalities. The radial boundary problem, time integration, peak search, quantum state and cosmology lie outside the proofs. The decimal intervals in the solver are hypotheses checked against numerical estimates, without certified rounding bounds.

**Next question for LAW-0466.** Can one quantized charge transfer set a ratio of visible and dark abundances that survives washout, entropy release and incomplete capture? Test the ratio before any mass fit. Keep the manuscript on hold.
