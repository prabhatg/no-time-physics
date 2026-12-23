|Sector|Prediction and test|Time source|Distance source|
|---|---|---|---|
|Gravity|Equal charge and winding at zero strain give mass with zero scalar weight. Test opposite imbalances in one field.|Fall and radial periods|Supplied bulk metric|
|Vacuum and cosmology|A static closed box of equal-ratio loops neutralizes the field. Change the boundary and measure the constant mode.|Static condition, no cosmic clock|Fixed connected volume|
|Dark matter|A pure winding carries energy and scalar charge. Test its opposite force against a pure phase charge and require lensing before a halo assignment.|No rotating phase in pure winding|Assumed exterior|
|Clocks|Count phase turns between radius maxima and vary excitation. The matched scalar redshift has the wrong sign.|Phase and radius records, supplied evolution|Comoving marker|
|Distance|A pulse period gives circumference at small amplitude. Deform the ring and compare chords.|Round trip and calibrated speed|Length inferred, shape supplied|
|QFT|Regular radial quantization gives equal squared-energy gaps. Test higher modes and phase slips.|Spectral beat with supplied ℏ|Radial half-line|
|Gauge and charge|Assigning electric charge to the conserved phase current gives twice the electron moment in Bohr units. Reverse winding.|Phase reference|Probe field and area|
|Particles and masses|First two excited family ratios cannot exceed 2 and 3. Test the lighter pure sectors and integer spin.|Rest energy standard|Tension sets radius|
|Quantum measurement|A charge-conserving partner measures a second difference. Compare with a radial transition at fixed labels.|Shared reference or unwrapped cycles|Detector and partner supplied|
|Statistical mechanics|Measure slip and loss versus temperature in a rotor solid or superfluid. A plasma adds screening that needs a separate test.|Preparation and dwell supplied|Apparatus and core scale|
|Strong and nuclear|An opposite-charge partner misses the proton radius. Compare nuclear mass defects including tension. No baryon or weak dynamics derived.|Capture spectroscopy|Elastic form factor and atomic ruler|

# LAW-0451 · Can circulating information acquire mass and generate its own gravity?

**A stable circumference is possible. The proposed universal law is rejected.** Store a compact phase on a closed loop. Shrinking the loop saves tension energy but costs more energy to carry the same phase charge $Q$ and winding $N$. At a fixed uniform strain $\phi$ the competition gives a rest energy and a preferred length,

$$
E(L)=\mu L+\frac{\pi}{L}(Q^2e^{-2\phi}+N^2e^{2\phi}),\qquad
M=2\mu L_*,\quad M R_*=Q^2e^{-2\phi}+N^2e^{2\phi}.
$$

Here $\hbar=c=1$ and $R_*$ refers to a circle. [The action and stability analysis](model.md) conserve energy including tension, motion and the strain field. Winding protects a label while the phase is defined. Many shapes have the same energy. Neither the core thickness nor survival through reconnection follows.

**The strongest new test connects force to a measurable wave.** If the stiffness field supplies gravity, the fractional response of rest mass to that field, $a$, and the traveling transverse ripple speed obey $a^2+(v_\perp/c)^2=1$. The fastest ripple lives on a massive loop with zero first-order scalar weight. For identical nonzero charge-to-winding ratios this neutral state is the unique static solution in the closed adiabatic field model. Different ratios allow repulsion. There is no tensor gravity. [Backreaction and residual forces](gravity.md)

![Family masses compared with CODATA and the scalar response versus transverse wave speed at zero strain](response.svg)

**Time and distance tested separately.** The phase advances exactly $Qe^{-2\phi}$ turns per radial cycle, even for large circular oscillations. A small-amplitude period also gives circumference via $cT_R$. The radial frequency varies inversely with total energy at fixed tension. Interpreting that frequency as the gravitational clock gives the opposite redshift from the loop's fall. The [clock calculation](clocks.md) includes a quantum version. The action already supplies Lorentzian time, distance and $c$. A fixed-spacetime vorton gives identical records across every row above. With identical record distributions and matched priors the origin Bayes factor is one separately for time and distance.

**Why the particle proposal fails.** Calibrate the electron once. Assign the next two windings to the muon and tau. The predictions are 1.581 and 2.236 electron masses. Even arbitrarily retuning a common positive stiffness cannot reach the measured 206.77 and 3477.23. The predicted electron circulation radius is 772 fm and the angular momentum is one unit of $\hbar$. [Measurements, likelihoods and limits](data.md) · [Earlier laws, literature and independent challenges](review.md)

**Proposed lab test.** Hold winding and charge fixed. Two local actions agree on every specified resting calibration and predict normalized radial curvature **1 versus 46/55**. Use a passive ring of phase rotors to measure the difference. The [design](lab.md) reaches its power target conditionally. There is no hardware result. An analogue success would leave the particle and gravitational failures intact.

No new universal constant or verified particle number follows. Tension is calibrated, the strain normalization $F$ and probe coupling are free, and the phase period and conversion between action and phase are supplied. Portfolio unchanged at 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Reproduce and challenge

[Protocol](gate.md) · [450-entry screen](prior.tsv) · [Dynamics](loop.py) · [Replay](loop.log) · [Data calculations](score.py) · [Scores](score.log) · [Figure code](plot.py)

[Lean](Work.lean) · [20 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51435468088) · [Z3](solver.py) · [16 exclusions and four witnesses](solver.log)

[ZIP](../../archives/LAW-0451.zip) · [SHA-256](../../archives/LAW-0451.sha256) · [Clean replay](../../archives/LAW-0451-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0451-handoff.md)

On Linux with Python 3.12 run **python -m pip install --no-deps -r requirements.txt** in the extracted directory, then **bash verify.sh --skip-lean**. For the full check run **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. The [script](verify.sh) compares the manifest, proof output, solver and figure exactly, floating outputs to relative tolerance .000003 or absolute tolerance 1e−90, and tighter identities inside the dynamics code. Rebuilding the [prior ledger](prior.py) and opening cross-study links require the full source tree.

**Next falsifier.** Can a finite-core defect supply a universal coupling of its total conserved stress to two tensor modes while retaining a measurable internal clock? Test the pair $(1,2)$ and $(2,1)$ first. Their equal masses and opposite scalar responses expose any residual stiffness force before assigning particle names.
