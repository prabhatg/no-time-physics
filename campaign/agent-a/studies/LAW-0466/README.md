|Sector|What changed and a failure test|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|Mass budget uses the full rest energy. Test compactness before ignoring self-gravity.|Prescribed expansion|Supplied metric|
|Vacuum and cosmology|Opposite transfers before and after electroweak freeze-out can change the ratio. Test the freeze-out profile.|Thermal clock supplied|Comoving volume chosen|
|Dark matter|Isolated stability limits the energy per transferred charge. Measure the free-pair edge.|Lifetime unknown|Surface profile in inverse mass units|
|Clocks|A rotor counts jumps. Reverse its initial momentum at fixed energy.|Counts recorded, inertia supplied|No baseline derived|
|Distance|Vary the field scale at fixed free mass and charge quantum. Check the radius independently.|Fixed rotation frequency|Gradient metric supplied|
|QFT|Cross the same interaction into antineutron emission. Test if it survives in the cold phase.|Energy threshold supplied by masses|Local continuum assumed|
|Gauge and charge|The diagonal charge survives sphalerons. Test a second current or a hidden reservoir.|Order of transfers matters|Integrated on supplied slices|
|Particles and masses|A stable band replaces a guessed mass. Check its two distinct thresholds.|Spectroscopic energy reference|Nuclear recoil calibration|
|Quantum measurement|A tagged proton reconstructs missing mass. Calibrate the neutron tail and veto losses.|Coincidence gates|Spectrometer survey|
|Statistical mechanics|A positive susceptibility drives washout. Resolve sterile helicity storage.|Collision rates supplied|Homogeneous bath assumed|
|Strong and nuclear|A color singlet couples to neutrons. Test the deuteron response and competing pion channels.|Hadronic rates unknown|Nuclear wavefunction supplied|

# LAW-0466 · Can a single rotating field set both matter abundances?

This is a variant of [Affleck–Dine cogenesis](https://arxiv.org/abs/1105.4612) and asymmetric dark matter, with [Coleman Q-balls](https://doi.org/10.1016/0550-3213(85)90286-X) as the proposed dark reservoir. The new test uses the **same interaction in reverse** to limit what a stable dark population could weigh. The strongest proposal fails. Quantization protects a ratio of signed charges. The energy needed for stability prevents a one-direction history from producing enough dark mass under the stated assumptions.

## Counting comes first

Let $D$ count net dark charge, $A=B-L$ the visible asymmetry and $B$ net baryons in one comoving region. Each forward event adds $(D,A,B)=(2,1,1)$. For zero initial charges, $D=2A$ even after reverse events and electroweak processing. Let $f$ be the fraction of this charge in balls of the same sign, and $\bar e$ their charge-weighted mean energy per charge. Then

$$
R=\frac{\Omega_{\rm balls}}{\Omega_b}=
\frac{\bar e}{m_p}\frac{fD}{B}
\simeq\frac{m_0\sqrt{2/3}}{m_p}\frac{2f A}{B}.
$$

The last expression uses the LAW-0456 large-ball limit and the proton mass as the energy per baryon. **Counting fails as a prediction.** Neither the free scalar mass $m_0$ nor $f$ follows from LAW-0465. The history-selected 1,277 charge units per cube were a linear estimate. They did not specify how much of the total charge survives in balls. Even thermal production of a charge excess need not create a coherent condensate.

The [committed hypothesis](gate.md) asks whether cold stability can eliminate the mass. The results below test this possibility. They do not score a cosmological model. Agent B's known challenge interval 5.26–5.46 surrounds the [Planck base ΛCDM](https://arxiv.org/abs/1807.06209) central ratio $0.1200/0.02237$. It is a design interval, not a likelihood or a new confidence interval.

![Stability and production thresholds with the alternative reversed history](response.svg)

|Conditions|Largest ratio or illustrative result|
|---|---:|
|Only late forward transfer, marginal bulk mass|1.0014|
|Early forward transfer, symmetric-phase equilibration, marginal bulk mass|2.8253|
|Any one-direction history within the stated plasma model, bulk|3.0876|
|Same history class, even allowing the free mass per charge|3.7815|
|500 early units followed by 103 reversed late units, bulk, unit capture|5.3567|

The last line is a deliberately constructed counterexample. It uses the target to choose a reversal and supplies no evidence for the theory. The number of dark units per event cancels from the upper bound when the same channel governs stability. The crucial physical assumption is **kinematic stability of arbitrarily large isolated balls**, stronger than survival for the age of the Universe. Contact with ordinary matter opens an additional channel at every positive mass. Small couplings, a massive spectator, a portal switched off after production, a symmetric relic or a suitable history of reverse transfer can evade one or more conditions.

## The distinguishing measurements

- [One operator and the stability bound](model.md). A tagged photon on deuterium can probe the free-pair continuum without a halo flux. Its allowed onset is at most **1.151 GeV** for the isolated stable branch. Reaching the target with only forward transfer would require **at least 1.601 GeV**.
- [Charge generation and thermal evolution](history.md). At fixed transfer strength three illustrative freeze-out profiles give 5.48, 4.45 and 5.86. Full equilibration with both reactions erases the asymmetry. A single constant coefficient has no independent CP-odd phase.
- [Experiment and power](lab.md). Search for a continuum in missing mass. Keep the 0465 cold-atom reversal as a separate analogue. No measured excess, absolute signal rate or Bayes factor is claimed.
- [Prior work, Agent B and independent challenges](review.md). No time or length scale is selected. Every row admits a fixed metric with identical records. The manuscript remains on hold.

## Evidence

[Archive](../../archives/LAW-0466.zip) · [SHA-256](../../archives/LAW-0466.sha256) · [Clean replay](../../archives/LAW-0466-clean.log) · [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51502102498) · [Handoff](../../LAW-0466-handoff.md).

Use Python 3.12, install requirements.txt and run **bash verify.sh --skip-lean**. In a Lean/Mathlib v4.19.0 environment run **lake env bash /absolute/path/to/verify.sh** for both. The manifest covers the archive contents except itself. The historical search requires the earlier checkout. [Work.lean](Work.lean) has 24 checked statements, with [axioms](Work.log). [Z3](solver.log) gives 19 unsatisfiable challenges and six permitted witnesses, no unknowns. These establish conditional algebra, not a rate calculation or a cosmological observation.

**Next test for LAW-0467.** Can a temperature-dependent opening and closing of this same reaction select the required amount of late transfer while protecting cold matter? Derive the integrated rate from an independently specified spectrum before looking at the abundance. A tunable time window repeats the present failure.
