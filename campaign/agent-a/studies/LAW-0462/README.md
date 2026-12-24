|Sector|What changed and what could fail|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|Relaxed dilation gives attraction but has no tensor waves. Test its excess radiation.|Source phase|Continuum coordinates|
|Vacuum and cosmology|A uniform mode needs boundary data. Test whether homogeneous expansion fixes it.|No expansion law|Box or open boundary|
|Dark matter|A rigidly translated static cloud has divergent inertia. Test a finite-age moving halo and lensing.|Formation history needed|Radial cutoff|
|Clocks|Two conservative time rules give different intervals. Test the beat on withheld modes.|Phase counts and supplied reference|Mode labels|
|Distance|The frequency product reconstructs a pitch given a speed. Check an independent survey.|Calibrated rates|Cell count and speed|
|QFT|A positive quadratic response has a slow scalar pole. Test detuning and loss.|Fourier frequency|Gradient scale|
|Gauge and charge|One global shift charge closes. Test two independent local shifts for constraint closure.|Ordered links|Supplied incidence|
|Particles and masses|Rest mass is the source by assumption. Test equal-energy bodies with different internal motion.|Preparation clock|Source profile|
|Quantum measurement|A dark resonance tests the readout. No quantum probability rule follows.|Detector integration|Calibrated projections|
|Statistical mechanics|Reversal changes the kick sign. Check heat and support work for hysteresis.|Ordered reversible steps|Mechanical frame|
|Strong and nuclear|No binding law. Compare free and bound mass response at equal total energy.|Transition reference|Supplied nuclear size|

# LAW-0462 · Can spacetime recoil generate gravity and set its own clock and ruler?

**The moving nodes catch the entire missing angular impulse. The proposed gravitational medium fails.** The mechanism extends variational mechanics with a movable sampling frame. As in Lee and Kane–Marsden–Ortiz, varying the time links can conserve a discrete energy. Here that construction closes the specific nonlinear exchange from #979. Its conserved wave charge agrees with mechanical rotation in a four-cell apparatus. An eight-cell test separates it from spatial translation.

![The frame impulse reverses with phase. Two models that agree on static forces radiate different amounts.](response.svg)

[Decision record](gate.md) · [Mechanics and proofs](nodes.md) · [Force and geometry](gravity.md) · [Radiation and data](radiation.md) · [Lab design](bench.md) · [Prior studies and review](review.md) · [Agent B handoff](../../LAW-0462-handoff.md)

## One conjecture, four decisions

Suppose event nodes have inertia. They receive the momentum of an interacting wave and can relax compression by changing an internal coordinate. Hypothesize that the resulting recoil supplies the long-range force, the gravitational signal and the physical standards used to measure both. The coupling between the finite mechanical example and continuum is explicitly identified in the force calculation.

1. **Charge passes within its definition.** At every interacting step the node and field charges sum to a constant. After six steps the first-order node impulse is $+(9/16)\lambda\sin(4\alpha)$, the opposite of LAW-0461. A dynamical time link can conserve discrete energy, and the autonomous mechanical version conserves ordinary energy. The general displacement charge is distinct from physical spatial momentum.
2. **Stop the gravity claim.** Relaxation changes a contact response into an inverse-square attraction. A propagating compression is scalar. There are zero tensor polarizations. The primary density coupling also gives at least **1.833855 times GR's quadrupole power** for identical compact, slow trajectories, fixed static G and positive front speeds up to c. This is a conditional calculation. A reflected coupling matches even the static contact term and has zero leading radiation at the gap.
3. **Time and distance remain independent open questions.** Frequency differences count beats and products measure a wave number after supplying c. Equal free periods and equal first-order impulses allow different adaptive intervals. Scaling speed and pitch together preserves all mode records. In every row of the table a fundamental metric with identical records remains possible.
4. **Build a discriminating analogue.** A free frame should gain about 2.25 μN m s per period at the design setting. A clamped frame transfers it to the support. In a second device, two ways of driving the same material predict either a resonant response or a null at 100 Hz. No experiment has yet been run.

## What the construction spends

G, pitch, the #979 choice n=2 (or the reference step) and the spacetime signature all remain supplied. **Zero of those four removed. Zero unconditional dimensionless constants predicted.** The following counts specify the convention. With the #979 field units and reference step fixed, the node extension selects four dimensionless settings, inertia I, relative stiffness 1/2, quartic λ at unit amplitude and adaptive coefficient A. In the continuum choose c, G and Ω as scales. The response uses three front speed ratios and the source choice r. For an absolutely calibrated material displacement also supply $g/c^2$. That makes nine listed settings across the two descriptions, including one discrete coupling choice. Geometry, three dimensions, equal fronts for the beat, the absence of a bare scalar stiffness, source profiles, anchor geometry, initial data and readout functions are structural or apparatus assumptions outside that count. No fit selects them.

The conditional coefficients 9/16, the eight-site contrast $\sqrt2$ and the radiation bound follow from the actions. The five-mode replay recovers supplied scales. No likelihood favors emergent time or distance separately over a rival with identical records. The strongest new restriction is that slow compressional radiation remains too costly even when the two front speeds are allowed to differ.

## Reproduction

[Lean](Work.lean) · [19 axiom reports](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51486430640) · [Z3](solver.py) · [16 exclusions and 6 witnesses](solver.log) · [Fixed and continuous](stage.log) · [Variable steps](adaptive.log) · [Waves](waves.log) · [Timing](timing.log)

[Archive](../../archives/LAW-0462.zip) · [Checksum](../../archives/LAW-0462.sha256) · [Clean replay](../../archives/LAW-0462-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

Use Python 3.12 on Linux. From an extracted study directory in a clean virtual environment run **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. For the additional proof replay use **bash verify.sh** with Lean and Mathlib v4.19.0 available. Hashes, solver output and figure compare exactly. Numerical tokens allow relative 0.000003 or absolute 1e−90. The prior index and links to earlier studies require the full checkout. The formal checks cover algebraic implications under the stated hypotheses, not the empirical validity of the model.

**Next test for LAW-0463.** Can a closed surface of exchange events carry the recoil as a boundary momentum flux, with no independent bulk compression wave? Derive the charge of a translating source and demand cancellation on gluing two regions. Test the same surface rule against an interior quadrupole and the eight-cell mixed-mode translation control before introducing any Einstein kernel. The manuscript remains on hold.
