|Sector|Prediction, test and status|Duration input|Length input|
|---|---|---|---|
|Gravity|Newton feedback adds force diffusion. Test the heat floor and the signed two-probe covariance. Strong bandwidth in conflict.|Common tick and laboratory time|Poisson kernel and cells supplied|
|Vacuum and cosmology|White noise adds energy. Require a compensating stress tensor before extrapolating to cosmic expansion.|Preferred slicing|Regulator and homogeneous volume needed|
|Dark matter|Mean fluctuating force vanishes. Compare dispersion growth with persistent attraction. No halo mass predicted.|Observation time|Force-mode overlap|
|Clocks|For a localized transition with mass difference ΔE/c², test decoherence quadratic in ΔE at fixed profile. Absolute g needs a supported frame.|Independent phase reference|Mass profile and redshift step|
|Distance|Translate a mass and measure the separation-dependent visibility. Rulers remain supplied.|Exposure time|Euclidean separation and source shape|
|QFT|Nonlocal simultaneous feedback requires a causal completion. White gamma extension fails the Ge count test.|Instantaneous update|Global field measurement|
|Gauge and charge|Check spontaneous radiation with nuclear coherence and electronic screening. No charge law follows.|Photon frequency and live time|Nuclear and atomic form factors|
|Particles and masses|Test mass-squared visibility loss. Existing beam sensitivities are weak. Masses are inputs.|Flight or trap time|Trajectories and radii supplied|
|Quantum measurement|A collective record can entangle branches. Test the partial transpose or require a strictly local mediator.|Ordered interventions|Chosen mode overlap|
|Statistical mechanics|At least 84.03 pW/kg recovered in copper under stated assumptions. Compare a blind heat balance.|Thermometer and thermal times|Wave-number band and absorber geometry|
|Strong and nuclear|Cu recoils reach about .082 eV in the band. Check nuclear coherence and multiphonon recovery. No binding law.|Phonon relaxation|Nuclear size and lattice supplied|

# LAW-0437 · Does gravity made of records heat ordinary matter?

**The strong model predicts more heat than the published copper budget allows, conditional on thermalization.** It also fails a separate germanium test if its noise extends to gamma-ray frequencies. These are tests of specified physical dynamics. A classical spacetime origin in general remains undecided.

[Study commitment](gate.md) · [Model and proof](derivation.md) · [Observed data](data.md) · [Proposed laboratory experiment](lab.md) · [Counterexamples](rivals.md) · [Literature](prior.md)

![Predicted heating and proposed decision](gravity.svg)

## What was at stake

A positive three-outcome measurement writes a gravitational acceleration estimate at every oriented cell face. Feedback from those records produces the Newtonian phase. When the recording probabilities respond with unit gain to the fractional potential step, the matter decoherence rate is **1.00114887 times the gravitational self-energy of the branch difference divided by ℏ**. The same channel adds momentum variance to every mass. The response rule is new to this project. The underlying measurement-feedback and Diósi–Penrose mechanisms have established precedents.

* With unsuppressed spatial angular wave numbers through 5 × 10¹¹ per meter and white response through the relevant nuclear transitions, the calculated specific power is at least **93.46 pW/kg**. At 90% recovery and 99.9% nuclear mass, the floor is **84.03 pW/kg**. The cited 17 kg cold-stage analysis estimates roughly 10–15 pW/kg of persistent or unexplained power. It does not provide a calibrated likelihood for this residual. Recovery of microscopic deposition remains a critical assumption.
* The stronger white radiation extension gives about 65,774 signal counts against 576 observed in the specified Ge window. The fixed-background natural log likelihood ratio is about −62,966. A frequency cutoff can invalidate this extrapolation. The copper comparison uses a much lower frequency range.
* Changing measurement strength alone cannot repair the heat problem. A smoother mass kernel or reduced bandwidth could. The [alternative](rivals.md) changes the spatial force law. A classical outcome alone also fails to guarantee that gravity cannot entangle two systems because the proposed readout measures a joint observable.
* The prospective test takes **16 independent copper heat measurements** with a mean threshold of **45 pW/kg**. Under the locked Gaussian conditions its false-positive probability is .00135 and power .99977. No new hardware data, facility commitments or vendor quotes. A high result would require independent background tests. It could not prove a unique origin.

## Origin and parameter ledger

Every row permits a fixed metric with the same records and feedback. The matched origin likelihood ratio and matched-prior BF remain one separately for **time** and **distance**, with zero origin Fisher rank. Removing the supplied tick removes the SI normalization. Removing the supplied spatial metric removes the acceleration map, density of faces and separation law. A thermodynamic arrow was assumed in discarding the records. A dynamical metric or relational clocks would need new response equations to predict a difference. Twenty-six origin ties from 0412 through 0437 coexist with a decisive difference between specific noise models.

Portfolio unchanged at 15 supplied, 20 inclusive, one earlier conditional and zero unconditional derived numbers. H has no post-data fitted gain. Its trit gain, response bandwidth, face count, slicing, irreversibility and dynamics are assumptions. The coefficient is a conditional numerical forecast of a challenged hypothesis, with no promotion to a measured constant. Manuscript held.

## Reproduction

[Lean source](Work.lean) · [Axioms](Work.log) · [Successful proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51352576324) · [Z3](solver437.py) · [Solver outcomes](solver437.log) · [Weak limit and entanglement](physics.py) · [Physical values](physics.log) · [Likelihoods](compare.py) · [Data replay](compare.log) · [Frozen rule](decision.py) · [Boundary tests](decision.log)

Lean and Z3 check scalar identities, inequalities, rivals and decision arithmetic. The continuum derivation, data mapping, numerical tails, applicability of the approximations and physical interpretation have separate analytic and numerical checks. The first Lean run left two proof steps unresolved. The corrected version passed all eleven declarations.

[Archive](../../archives/LAW-0437.zip) · [Digest](../../archives/LAW-0437.sha256) · [Clean replay](../../archives/LAW-0437-clean.log) · [Agent B handoff](../../LAW-0437-handoff.md). With Python 3.12, [pinned packages](requirements.txt) and Lean with Mathlib v4.19.0 on its search path, run `bash verify.sh`. Use `--skip-lean` when Lean has been run separately. Links to earlier studies require the repository. The archive replays the transcribed statistical summaries, without downloading external data.
