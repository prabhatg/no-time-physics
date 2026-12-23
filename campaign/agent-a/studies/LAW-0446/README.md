|Sector|Result and next falsifier|Duration source|Length source|
|---|---|---|---|
|Gravity|Stationary modes attract. A moving bound body fails. Compare current and directional stress in a transverse boost.|Phase on supplied evolution|Green function on cubic graph|
|Vacuum and cosmology|Unforced constant mean is free. Test drift under vacuum fluctuations and boundary changes. No cosmological constant prediction.|Background phase|Prescribed graph and boundary|
|Dark matter|A neutral harmonic with no electromagnetic fraction has a different fall response from baryons under H10. Compare lensing and motion. No abundance derived.|Orbital clock supplied|Inferred optical metric|
|Clocks|Yb⁺ annual modulation rejects the gauge rule. Compare Sr and Yb across heights.|Counted internal phase, common generator|Surveyed baseline|
|Distance|All nine continuum attenuation transfers miss 1%. Test decay on different axes and a changed graph.|Static, after settling|Amplitude ratio in hops|
|QFT|Three scalar gaps arise. Test degeneracy and pole stability under interactions.|Harmonic phase, supplied ℏ|Momentum from adjacency|
|Gauge and charge|Equal light cones allow different impedance. Test Coulomb binding against propagation.|Wave phase|Local atom size and graph|
|Particles and masses|A rival matches two gaps. Measure the third. Unit action gives Planck-scale masses. No weak or fermionic spectrum.|Gap frequency|Inverse mass in calibrated cells|
|Quantum measurement|Compare optical phase, recoil and state-dependent acceleration. Log phase slips.|Interrogation reference|Independent optical range|
|Statistical mechanics|Hamiltonian energy transfers reversibly. Vary damping and temperature in oscillator arrays, solids, fluids and plasmas. No irreversible arrow derived.|Reset and drive schedule|Chain geometry supplied|
|Strong and nuclear|Electromagnetic mass sensitivity breaks free fall. Vary isotopes. QCD binding and moments remain external.|Nuclear standards supplied|Material source geometry|

# LAW-0446 · What can one microscopic exchange generate?

**The proposed rule generates three massive modes, a clock, a distance reading and an attractive scalar field. It fails as a theory of nature.** Six amplitudes at each graph vertex exchange with their neighbors. Their mean acts back on every internal oscillation. A faster oscillation costs more energy and sources more attraction. The same local action conserves energy. Its long-wave limit gives the known exponential metric. [Action and predictions](theory.md) · [Older-law and literature checks](review.md)

* **Mass.** The distinct gaps are 1, √3 and 2. Matching the first two does not determine the third. A positive eight-port rival gives 2.101003. With one quantum of action per cell the first mass is .282 Planck masses. No known elementary particle spectrum follows.
* **Time.** Phase advances give durations relative to a chosen internal clock. The action still supplies evolution and a preferred frame. Applying the same inertia to gauge links predicts an annual Yb⁺ clock ratio modulation of +2.29 × 10⁻⁹ compared with (−16 ± 13) × 10⁻¹⁸. The same rule predicts Ti–Pt η = −.00386, also excluded. [Joint analysis](clocks.md)
* **Distance.** The static spatial decay of a disturbance gives a ruler independently of timing. Its continuum prediction misses all nine discrete cases by 2.55–19.32%. Topology and the reference scale are inputs. Matching the continuum does not fix the graph.
* **Gravity.** Replacing the gauge rule with ordinary metric electromagnetism removes clock drift. The scalar still gives anomalous inertia for a moving bound source and a Nordtvedt coefficient of 8. The preferred-frame and lunar tests reject it. [Derivation and checks](gravity.md)

**Two results worth keeping.** A measured pair attraction and a gravitational redshift leave an ambiguity which a connected three-source energy can resolve in this family. And correcting scalar exchange with momentum flow restores the binding energy of co-moving bodies while still failing a transverse test. Requiring the latter to agree too gives the standard massless spin-two numerator in a restricted class. The graph has yet to generate its constraints.

![Mean-field response on the left and the predicted directional dependence of three exchange laws on the right](response.svg)

[Experimental designs](lab.md) include a Sr/Yb clock and free-fall comparison and a low-cost test of the hidden graph and three-source effect. These are proposals. The observational tests reuse published summaries. No new hardware data.

**Accounting.** A fundamental metric and field-dependent constants give the same continuum readings. A fixed graph with fundamental time gives the same microscopic records. For matched distributions every row permits an equal-record rival, with separate time and distance origin likelihood ratios of one. The new mass ratios and redshift coefficients are conditional numbers from a rejected model. The established ledger stays at 15 supplied, 20 inclusive, one conditional and zero unconditional fundamental numbers derived. The manuscript remains on hold.

## Reproduce

[Frozen gate](gate.md) · [445-entry ledger](prior.tsv) · [Graph code](exchange.py) · [Results](exchange.log) · [Trajectory](motion.csv) · [Clock code](clocks.py) · [Scores](clocks.log) · [Boost checks](direction.py) · [Output](direction.log) · [Figure](plot.py)

[Lean](Work.lean) · [14 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51413813397) · [Z3](solver.py) · [13 exclusions and four witnesses](solver.log). These verify algebraic implications including rigidity, the fall bound, boost polynomial, sensitivity difference and decision margin. The field reduction, variational reasoning, PPN interpretation and application to experiments are analytical and numerical work outside those proofs.

[Archive](../../archives/LAW-0446.zip) · [SHA-256](../../archives/LAW-0446.sha256) · [Clean replay](../../archives/LAW-0446-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B review request](../../LAW-0446-handoff.md)

On Linux with Python 3.12 in the extracted study run **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. With Lean and Mathlib v4.19.0 on the search path use **bash verify.sh**. The [script](verify.sh) checks the manifest, exact proof, solver, direction and plot outputs, numerical logs to relative 0.000002 or absolute 10⁻²⁸ and the trajectory to absolute 10⁻⁹. Rebuilding the earlier screen or following cross-study links requires the repository.

**Next question.** Can a bounded, positive-energy local exchange of directional stresses produce the current subtraction and independent transverse shear without adding a negative-energy oscillator or postulating tensor gauge constraints? Test co-moving sources, perpendicular beams, self-binding, radiative polarizations and unlike-clock impedance with one fixed normalization. Carry forward 0206, 0288–0293, 0420–0421 and 0441–0446 before proposing a repair.
