|Sector|Result and next test|Time input or reading|Distance input or reading|
|---|---|---|---|
|Gravity|No extra fall charge at fixed rate. Check heating when the rate varies across a superposition.|Calibrated proper interval|Assumed potential and trajectory|
|Vacuum and cosmology|No bound domain in empty space. Require an expansion and noise history before extrapolation.|No cosmic clock derived|Background geometry|
|Dark matter|An elementary dark carrier has no term. A bound dark pair would test the same mass scaling via its linewidth.|Assumed phase reference|Unknown source size|
|Clocks|Sr excludes independent unit returns. Compare a timed exposure and a return trigger.|Count plus supplied drift|Individual atomic domain|
|Distance|At fixed path a clock swap changes range variance. Repeat with an independent ruler.|Receiver count and start gate|Path, speed and reflector supplied|
|QFT|An interacting phase jump must respect total energy. Test the weak-contact limit on a doublet.|Evolution generator supplied|Separated domains assumed|
|Gauge and charge|Electronic and nuclear binding enter the same deficit. Compare neutral and ionized gaps.|Optical reference|Known electromagnetic trap|
|Particles and masses|Measured mass fixes the phase step. Free neutrinos add no damping. Test a bound versus free transition.|Internal gap and external gate|Measured baseline|
|Quantum measurement|Two histories agree for all fresh Ramsey records. Compare midway inversion.|Control pulses and readout|Co-located sites or supplied optical link|
|Statistical mechanics|Entropy can rise without heat in isolation. Measure energy transfer during contact in solids, fluids or plasmas.|Bath and dwell scales|Interaction region supplied|
|Strong and nuclear|The full mass deficit overpredicts optical dephasing. Test a nuclear and electronic gap on one isotope.|Phase standard|Measured nuclear and atomic structure|

# LAW-0449 · Does binding energy set an irreducible rate of clock decoherence?

**The proposed law fails.** If each quantum of binding action triggers an independent return, and each return advances internal time by the reduced Compton time, strontium should lose coherence in **3.615 milliseconds**. An optical lattice experiment reports **13 ± 1 seconds** with standard readout. The independent clock noise allowed at 95% confidence is at most .000319 of the proposed intensity under the fitted-time model. This tests a particular clock law. Binding stress alone fixes neither the arrival statistics nor the action per return.

[Hypothesis and derivation](theory.md) · [Measurements and likelihoods](data.md) · [Prior laws and reviews](review.md)

![Two optical clock times exceed the predicted ceilings, while two equally calibrated histories separate after an echo](response.svg)

**The harder problem is energy at a weak contact.** For two resonant atoms with exchange energy g, a change in swap expectation by one costs exactly g in the isolated one-excitation sector. Independent phase noise produces a finite contrast loss. Preserving mean energy for every nonzero g and approaching independent noisy clocks continuously at zero coupling are incompatible in this sector. A theory can include additional degrees of freedom, but must then predict their work. [Energy theorem and counterexamples](energy.md)

**An experiment survives the rejection.** Two processes give the same fresh Ramsey curve at every duration and gap. Reversing the phase at the midpoint predicts **.367879 versus .842339** contrast at one calibrated decay time. [Laboratory proposal](lab.md) distinguishes independent increments from a specific memory process. A fixed-time simulator with the same process also passes. Time and distance separately have origin likelihood ratios of one with matched record laws and priors in every row above.

**Status.** No new experimental run, absolute mass, gravitational constant or spatial grain derived. The clock uses supplied drift and a gate. No general interacting energy closure. The ledger remains 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Reproduce

[Protocol](gate.md) · [448-entry screen](prior.tsv) · [Clock inputs](observations.csv) · [Likelihood code](fit.py) · [Fits](fit.log) · [Independent checks](rivals.py) · [Results](rivals.log) · [Figure](plot.py)

[Lean](Work.lean) · [15 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51428695649) · [Z3](solver.py) · [13 exclusions and five witnesses](solver.log) · [Formal scope](review.md)

[ZIP](../../archives/LAW-0449.zip) · [SHA-256](../../archives/LAW-0449.sha256) · [Clean replay](../../archives/LAW-0449-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0449-handoff.md)

On Linux with Python 3.12, run **python -m pip install --no-deps -r requirements.txt** in the extracted study, then **bash verify.sh --skip-lean**. With Lean and Mathlib v4.19.0 in the search path use **bash verify.sh**. The [script](verify.sh) checks hashes and compares solver, figure and proof outputs exactly. Floating outputs allow relative tolerance .000003 or absolute tolerance 1e−90. The prior ledger generator needs a source checkout.

**Next question.** Can a local quantum bond carry exactly the energy missing from the pair, recover independent clocks continuously at separation, and predict a detectable joint correlation between a phase echo and bond recoil? Require a coupling fixed independently of the target and compare conventional reversible interactions before assigning new physics.
