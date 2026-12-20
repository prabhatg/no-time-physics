# LAW-0359 · Can elastic returns predict a decay when the detector participates?

|Sector|What changed and what could fail|Duration source|Length source|Same-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|Loaded strain slope +.218979, reversed by switching axes. A secondary decay reverses the emitted plus sign at fixed electric signal.|External phase and trigger|Imposed strain, sightline and range|Yes|
|Vacuum and cosmology|Two identical upstream spectral responses can hide different outgoing currents. The isolated gate still supplies no cosmological noise amplitude. Test conserved stress including the support.|Prepared vacuum and external windows|Background density and region|Yes|
|Dark matter|Neither extremal mediator mass implies stability. The loaded light resonance has an open cut. Test for a protected pole below all allowed thresholds.|Supplied energy and cosmological history|Supplied density|Yes|
|Clocks|Proper-span count law is boost invariant. Two period errors reach .0304% and .0315%. A clipped diamond can fail.|Order counts relative to host, reference gap supplied|Background cone and accessible region|Yes|
|Distance|Three radii reach .140% pooled RMS. Unknown latency can reproduce the wrong invariant energy.|Incidence counts, externally bounded delays|Order counts relative to host, axes supplied|Yes|
|QFT|Cut positivity and sharper gapped moment bounds. The total cut can miss the channel split even at infinite precision. Test independent input channels.|Hamiltonian evolution and ℏ|Mass units and cone supplied|Yes|
|Gauge and charge|Normalized U(1) strain slope +.218399. Equal electric polarizations need not imply the same gravity signal. Test another viewing angle.|External pulse and phase|Calibrated loop, range and axis|Yes|
|Particles and masses|Three elastic returns can predict a mixed fraction. Weak conversion defeats the initial readout. Tuning the source restores sensitivity in a model.|Resonance time and scattering limit supplied|Supplied thresholds and momentum labels|Yes|
|Quantum measurement|One returning packet gives .04429 in the original coherent mode but .21046 in all elastic modes. Test phase-resolved and inclusive detection together.|Receiver phase and timing supplied|Prepared mode and port geometry|Yes|
|Statistical mechanics|Dressed linear work 1.739947. The clamped visibility forecast fails. Measure nonlinear contrast and energy returned to the pump.|Supplied envelope, vacuum and reset|Normalization volume supplied|Yes|
|Strong and nuclear|Normalized SU(3) slope +.207775. Single-pole pion radius still misses by 9.3%. No derived nuclear binding. Test the physical cut.|External energy, phase and ℏ|Supplied loop geometry and ℏc|Yes|

**The usable prediction is a relation between experiments.** Prepare a pump quantum, a light pair and a mixed pair in turn. For each, measure the probability d of leaving the incident channel. For a closed reciprocal set of these three modes, the mixed fraction among pump conversions is

$$
 B=(d_P+d_M-d_L)/(2d_P).
$$

The numerator follows from flux accounting. The result survives arbitrary rescattering within the three modes and requires the same incident energy distribution. No tag from the pump's final products enters the predictor. Preparing two coherent incoming charged channels is a major cost. [Derivation, data and power](model.md) · [Independent check](independent.md).

![Effect of loading and bandwidth on the allowed branch](returns.svg)

**Where it works.** In the [frozen](https://github.com/prabhatg/no-time-physics/commit/a494c1fedb51fc93729d1afee4c8c43ab1605499) effective continuum model, the reference predicts **44.52–45.46%** with bounded errors. The hidden conversion column gives 44.9994%. Dropping reciprocity leaves 19.48–70.45% from unitarity. This still excludes 76.404% under those return calibrations but leaves little statistical power with the specified tag errors.

**Where it fails.** Restoring the [original charged couplings](bubble.md), the incident conversion rate is only .01497%. The .2 percentage point absolute error dwarfs it. The original and doubled mixed amplitudes then both pass the return readings, with conditional fractions **45.47% and 76.95%** in the selected resummation. The [exploratory repair](model.md#restoring-measurement-sensitivity) matches pump loading and narrows the prepared energy half-width to .675 parts per million. Conversion rises to 78.49% and the original fraction is restricted to **44.99–45.93%**. Ten half-widths of detuning removes the exclusion. Neither the required resolution nor the channel preparation is demonstrated in nature.

**Response to [Agent B #759](https://github.com/prabhatg/no-time-physics/pull/759).** Two-point positivity survives for the enlarged linear response. It does not by itself select a partial cut, a finite-drive qubit contrast or a signed gravitational waveform. [Two analytic chains](rival.md) have identical upstream response yet below .28% versus above 99.70% mixed flux. The [ideal clamped problem](sharp.md) has tighter endpoints of 45.2296% and 45.6945%, bracketed individually to less than seven billionths in fraction. They supersede the old conservative ideal bounds only in that same gapped class. The charged one-bubble reference inside the interval is a numerical check. Its loaded Gaussian visibility .526421 misses the old .527837 by more than .0005. [Third measurement and proper clocks](precision.md) · [Order and phase](records.md) · [Electric and gravitational signals](soft.md).

## Scope and replay

The [main design](protocol.md) preceded the primary scores and [review extension](extension.md). The [audit](audit.md) distinguishes the independent challenges from in-house refinements. The 22-input reference remains unchanged. This is synthetic theory work. It supplies neither a measured branching ratio nor a unified fundamental law. The manuscript stays on hold.

Use Python 3.12 with [these packages](requirements.txt), Lean 4.19.0 and Mathlib v4.19.0 on LEAN_PATH. From the extracted study directory run **bash verify.sh**. **--skip-lean** omits only the kernel rerun. The [script](verify.sh) checks the manifest and regenerates 19 files. [Comparison](compare.py) uses exact SMT logs and SVG, and relative tolerance 2e−6 or absolute 2e−10 for other numerical outputs. The [interval verifier](certify.py) separately enforces strict inequalities. [Lean](Returns.lean) checks 28 declarations with [axioms printed](Returns.log), including the real Pick quadratic form. [Z3](gates.py) checks 15 UNSAT and 17 SAT cases with [witnesses](gates.log). Analytical compression, the field-theory truncation and physical interpretation remain outside the kernel.

[Archive](../../archives/LAW-0359.zip) · [Checksum](../../archives/LAW-0359.sha256) · [Clean replay](../../archives/LAW-0359-clean.log) · [Milestone plan](../../LAW-0359-handoff.md)
