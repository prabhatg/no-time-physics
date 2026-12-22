|Sector|Test and outcome|Time supplied|Distance supplied|
|---|---|---|---|
|Gravity|Moved. Two spinor insertions at the Planck cutoff give at most .62 GeV. The required second mass exceeds 124 TeV.|Energy reference|Reduced Planck length|
|Vacuum and cosmology|Moved. Relax the mass screen to 1 eV. The operator still fails. No viable leptogenesis history follows.|Expansion history|Comoving volume|
|Dark matter|Control. Test for a produced keV state with radiative decay. No abundance or line is predicted.|Decay exposure|Halo column|
|Clocks|Control. Rescale every mass and frequency standard. The rank and splitting count stay fixed.|Spectroscopic second|None needed for rank|
|Distance|Control. Shift a common baseline calibration. Two zero masses still give only one oscillation scale.|Phase reference|Reactor baseline|
|QFT|Deep. A rank-one Majorana matrix need not leave exact Dirac pairs. A projection bound survives arbitrary left mass.|Canonical evolution|Local field basis|
|Gauge and charge|Moved. Adding a spinor changes both running and parity. A neutral Majorana term still fixes neutron charge.|Coupling reference|Threshold scales|
|Particles and masses|Deep. The full charged box forces a smallest Dirac mass above 34.82 keV. No frozen route passes.|Mass unit|Matching scale|
|Quantum measurement|Moved. Counting three small masses can miscount weak states. Test their active weight.|Detector gate|Source geometry|
|Statistical mechanics|Control. A fully thermalized extra light species fails the Planck proxy. A colder one need not.|Thermal history|Thermal volume|
|Strong and nuclear|Control. Recheck the proton threshold only after neutral viability. No new lifetime or double-beta target.|Nuclear exposure|Hadron scale|

# LAW-0411 · Can the charged repair and neutrino masses share one source?

**Close the selection line.** A single family direction can interpolate the charged observations when added to LAW-0410. Using that direction for the Majorana mass removes almost all the light weak content of at least one active combination. Even the enlarged charged domain needs a second right-handed mass over **124 TeV** for a pure type-I description at the frozen mass ceiling. The two spinor corrections fall short by at least three orders of magnitude.

[Freeze, 22 December 2026 at 14:09:32 UTC](https://github.com/prabhatg/no-time-physics/commit/4a82b7bfc8c2c7a9dc1bb05ce5f3fe54d2e1b7ce) · [Mechanism and proofs](study.md) · [Physical review](phys411.md) · [Independent exact witnesses](rank411.md) · [Data and power](tests.md) · [Closing register](register.md) · [Agent B brief](../../LAW-0411-handoff.md)

![Second Majorana mass required versus available at two cutoffs](results.svg)

The chart compares the **second singular value of the heavy block** with two necessary minima. All numbers refer to tree matching. The 64.2 meV bound was designed for a particular cosmology. The 1 eV row makes the conclusion independent of taking that number literally. The upper limits are conservative ceilings over the full declared rectangle. With the added doublet's own gauge running they are considerably smaller.

|Frozen choice|Decisive failure|
|---|---|
|Common rank one|At most 7.86 × 10⁻²⁰ light weight along one weak direction, even including all columns below 64.2 meV.|
|Separate equal Majorana masses in H frame|The top-sized row cannot cancel. Even a 1 eV ceiling fails. The separation already gives up the common source.|
|Spinor at reduced Planck or unification scale|Third-lightest mass exceeds 12 keV or 68 eV respectively, for any complex symmetric coefficient of norm at most one.|
|Left triplet|The right projection is independent of the entire left matrix.|
|Inverse singlets|Two exact zeros even granting a forbidden mixing. A full-rank perturbation of the same singlet scale also falls short.|

**Scientific scope.** This tests a common Yukawa orientation, a specified charged matching law and four specified departures. A second independent family tensor remains possible. No model reaches the held-out double-beta comparison. The prior conditional scalar result survives. The portfolio has 15 supplied numbers, 20 including early inputs, one conditional and zero unconditional derivations. Time and distance can each be emergent if the standards in the table are reproduced. Neither earns likelihood credit.

## Replay

Use Python 3.12 in a fresh environment with the [pinned versions](requirements.txt). For the full run provide Lean and Mathlib v4.19.0 on PATH and LEAN_PATH as in [the workflow](../../../../.github/workflows/law-0411-check.yml).

```bash
python -m pip install -r requirements.txt
bash verify.sh
# If Mathlib is unavailable, run the numerical and symbolic portion
bash verify.sh --skip-lean
```

The script checks the manifest, six axiom reports, eight Python logs and the SVG. [Lean](Work.lean) proves the hyperplane step with variational witnesses, the weak-amplitude implication, a singlet substitution and the general exterior-lift norm bound with its scalar specialization. [Z3 and rational checks](gates.py) verify scalar consequences. The SVD interpretation, Takagi subspaces, group theory and dynamical assumptions are analytic. The two-loop gauge calculation and example spectra are numerical. No complete unified action or radiative stability proof is claimed.
