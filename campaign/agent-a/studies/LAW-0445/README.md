|Sector|Result and falsifiable check|Duration|Distance|
|---|---|---|---|
|Gravity|A regular curvature response gives one metric. Test cone containment and composition-dependent acceleration. Unit binding force fails.|Metric proper time|Metric intervals|
|Vacuum and cosmology|Check the scalar charge against Friedmann evolution. The .9 split hits a past fold. Positive vacuum input remains.|Rolling scalar and supplied M, V|Relative expansion from charge|
|Dark matter|A species with no deficit has no extra charge. Toward Earth it trails Ti by about 8.4 ppm in the rejected model. Compare dark and gas acceleration in a common potential.|Orbital time supplied|Tracer baseline supplied|
|Clocks|Compare two transition ratios at two heights. The same metric permits different gaps.|Counted phase with supplied gaps|Independently ranged heights|
|Distance|Compare metric null and scalar travel ranges as expansion doubles. The split predicts unequal ranges.|Scalar phase calibrated to proper time|Current and travel integrals|
|QFT|Test longitudinal and transverse speeds on a pump. A quartic term evades the selection test.|Local wave frequency|Metric wave vector|
|Gauge and charge|A Coulomb contribution enters only in the net deficit. Test isobars against a separate electromagnetic charge. No photon dynamics derived.|Spectroscopy reference|Metric lab path|
|Particles and masses|No separate lepton or baryon term. Compare isotope residuals against Z/m and A/m after predicting the deficit.|Input atomic gaps|Inverse gap scale|
|Quantum measurement|Test closure between transition frequencies and state-resolved fall with reversed momentum transfer.|Ramsey phase|Optical ranging|
|Statistical mechanics|An uncharged heat increment dilutes the proposed scalar charge per mass. Compare hot and cold samples with support and radiation controls. Feedback itself is reversible.|Bath and readout clock|Apparatus geometry|
|Strong and nuclear|Be versus Ti rejects unit mass-deficit coupling. Test isotope substitutions against binding sensitivity. QCD masses are inputs.|Nuclear reference|Source separation supplied|

# LAW-0445 · Can gravitational backreaction select one geometry?

**One metric per regular response, conditionally one kinetic channel, no unique physical clock.** Let matter and a connection define the action without supplying a metric. Its derivative with respect to symmetric Ricci curvature supplies an invertible metric density. When independent channels weight the same directional gradients differently, any weak timelike pump makes stable matter disturbances outrun the spin-two cone. Requiring that this never happens forces equal weights in the positive linear determinant family. Higher-gradient interactions give a counterexample outside that family. [Derivation and counterexamples](theory.md) · [Older-law checks](review.md)

**Does that fix time or distance?** The selected theory reproduces canonical Einstein-scalar dynamics. When expansion doubles from the specified initial state, the scalar advances by .341910 in reduced Planck units, proper time by 1.168023 and the metric null range by .838077 in the specified dimensionless units. The split rival gives different travel and clock records. Yet even on the selected solution two initially matched spectator clocks can drift and their local wavelength standards can separate. A fundamental dynamical metric with the same couplings gives identical records for every row above. Time and distance separately earn likelihood ratios of one for origin with matched priors. The calculation starts with a continuum connection, a Lorentzian branch and supplied scales. No derivation from event order, universal duration, absolute length or irreversible arrow.

**A strong prediction fails.** The unit scalar coupling to neutral binding energy predicts a Ti–Pt alloy differential acceleration of +6.916 × 10⁻⁶. MICROSCOPE reports (−1.5 ± 2.3 statistical ± 1.5 systematic) × 10⁻¹⁵. A rotating balance and lunar ranging independently reject the prescription. This extra charge is optional even with backreaction. Pure metric monopoles fall universally under the extra assumptions stated in the [data analysis](fall.md). Separately, a published power-law analysis tightens the old leading-template grain scale from 9.13 to **1.14 µm at 68%**.

**Lab proposal.** Use the same two internal states for the optical gap and the free-fall comparison. The conservative mass model relates a change of clock ratio to a weighted integral of measured accelerations. An accessible analogue instead tests how a wave changes the source that set its speed. No hardware observations. [Experimental designs, costs and power](lab.md)

![Travel time and reaction in the split analogue](response.svg)

**Accounting.** Three fixed force forecasts fail. The conditional zero spread and the wave identities are predictions within a chosen action. No new fundamental constant is derived. The portfolio stays at 15 supplied, 20 inclusive, one conditional and zero unconditional. The manuscript remains on hold.

## Reproduce and challenge

[Primary protocol](gate.md) · [Composition supplement](supplement.md) · [444-entry screen](prior.tsv) · [Numerics](affine.py) · [Expansion log](affine.log) · [Force code](fall.py) · [Force log](fall.log) · [Analogue](bench.py) · [Analogue log](bench.log) · [Additional checks](checks.py) · [256 unequal-weight trials and exact clock example](checks.log)

[Lean](Work.lean) checks 14 algebraic steps including the sign implication, charge derivative and decision margin. [Axioms](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51409690373) · [Z3](solver.py) checks [10 exclusions and 5 witnesses](solver.log). The variational derivation, physical assumptions and observational interpretation remain human-readable arguments outside the formal proofs.

[ZIP](../../archives/LAW-0445.zip) · [Digest](../../archives/LAW-0445.sha256) · [Clean replay](../../archives/LAW-0445-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0445-handoff.md)

In the extracted study on Linux with Python 3.12 run **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. With Lean and Mathlib v4.19.0 on the search path use **bash verify.sh**. The [script](verify.sh) compares proof, solver, additional checks and SVG exactly and rounded numerical tokens within relative tolerance 0.000002 or absolute tolerance 10⁻²⁸. Independent internal assertions check tighter model limits. Rebuilding the prior ledger and following repository links requires the full checkout.

**Next test.** Require a single operational standard for composite bound states under changes of internal energy. Try to derive the mass and gap response from conserved local exchanges rather than assigning charges to measured deficits. First challenge it with 0134–0136, 0163–0164, 0206, 0292, 0329, 0397–0400 and 0441–0445. A universal rescaling that a metric redefinition removes earns no emergence credit.
