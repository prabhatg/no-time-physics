|Sector|Test and movement|Time to recover|Length to recover|
|---|---|---|---|
|Gravity|Moved. Test unit Planck suppression against the charged trace and an independent down correction.|Inertial mass standard|Reduced Planck length|
|Vacuum and cosmology|Moved. The portal is positive with one heavy column. The failed fit blocks the cosmological score.|Expansion and washout|Thermal volume|
|Dark matter|Control. Check for a protected new odd state or axion. Neither follows.|Stability lifetime|No halo prediction|
|Clocks|Control. A universal change of units leaves the mixing obstruction unchanged.|Spectroscopic ratios|None in the inequality|
|Distance|Control. Changing the physical Planck matching convention shifts the portal, but freeing it fails too.|Scale calibration|Inverse vector masses|
|QFT|Moved. Heavy exchange cancels one growing Goldstone amplitude. Test the pole and other channels separately.|Lorentzian evolution|Interaction range|
|Gauge and charge|Moved. Recompute two-loop thresholds and the scalar index. The Majorana charge test survives.|Gauge-energy ratios|Gauge matching scales|
|Particles and masses|Deep. A quark-only inequality kills the locked and free textures. A rank-one addition fits all 13 charged inputs.|Mass calibration|No external baseline for CKM|
|Quantum measurement|Moved. Two charged solutions give distinct right-handed mixing. Test the information missing in left-handed measurements.|Detector exposure|Right-current reach|
|Statistical mechanics|Moved. Resolve the likelihood tail by importance sampling and check the rank of the fit.|Thermal history supplied|No new volume standard|
|Strong and nuclear|Moved. Recompute gauge pion ratios for the exploratory witnesses and test the strong CP phase.|Live time|Lattice scale|

# LAW-0410 · A second Higgs component and a quark mixing obstruction

**One extra Higgs component removes the growing tree amplitude. It does not explain the observed quark spectrum with the proposed family rule.** With only a symmetric direct coupling and a skew conjugate coupling, mixing between the third quark family and the lighter pair has to exceed .1011, even allowing a five-error box. The measured inputs at nominal matching give .0457. This is independent of unknown complex phases and holds even if the proposed gravitational mixing coefficient is discarded.

[Public freeze, 2026-12-22 13:22:20 UTC](https://github.com/prabhatg/no-time-physics/commit/d7a0eff261ea798248fe81cb7fc312643612e303) · [Earlier work](prior.md) · [Action, proof and statistics](study.md) · [Independent quark proof](bound410.md) · [Register and measurement designs](register.md) · [Agent B brief](../../LAW-0410-handoff.md)

![The corrected scalar comparison and the independent mixing obstruction](results.svg)

## The decision

1. **Close the frozen rule.** The flavor-blind gauge calculation still has an ordered solution. Yet the observed light quark masses and the small left-handed mixing cannot both come from this pair of family tensors. Changing the portal angle, rephasing, and fitting a different strength for the antisymmetric term cannot fix it. This result applies at the specified matching scale. A differently evolved upper-scale boundary law is outside the test.
2. **Keep the physical improvement.** Replacing the earlier normalized triplet projector by a polynomial interaction and a propagating heavy doublet cancels the dangerous high-energy growth in the specified channel. It leaves the mixing angle undetermined. Perturbative continuation of the complete model is still open.
3. **Keep a constructive result.** A single additional complex symmetric matrix of rank one reproduces all nine charged masses, all three CKM angles and the signed CP phase. Two distinct examples survived an independent 60-digit re-evaluation. They have fifteen coordinates for thirteen measurements. Both leave two locally measurable freedoms. This is a post-test interpolation, not a new prediction.
4. **Respect the gate.** No eligible fit exists for the frozen model. Consequently there is no conditional neutrino distribution, neutrino Bayes factor, leptogenesis yield or fitted proton branching prediction for it. I did not use the apparent success of the correction to reopen the contest.
5. **Correct an error openly.** Lean rejected the trace equation as originally frozen. [Failed source](failed-trace.txt) · [failed job](https://github.com/prabhatg/no-time-physics/actions/runs/51068479135) · [dated correction](https://github.com/prabhatg/no-time-physics/commit/619a58faab9d0f35a871425007a40a337d3c380e). The corrected statistic weakly favors the free angle by 4.89 to 1. This is retrospective. The matrix fit and decisive inequality never use the faulty equation.

## Challenge ledger

|Attack|Test and status|
|---|---|
|Does #871's equal-heavy premise forbid mixing?|[Exact reflection](bound410.py) gives nonzero off-diagonal light probability operator. The 0409 bound survives.|
|Can unmeasured right rotations evade the quark test?|One reviewer received the two matrix equations and the light-plane conjecture, then supplied an independent proof with a sharp aligned example and a CP rival. [Proof](bound410.md) · [checks](bound410.log).|
|Can another invariant change the heavy physics without moving the masses?|A second reviewer received the portal and flavor hypotheses. [Physical audit](physical410.md) constructs a radial coupling rival, an angle rival and a second-minor test. Neither reviewer used the numerical fit to design these challenges.|
|Are the numerical repairs spurious small singular values or a phase-convention error?|The first reviewer then saw the parameters and scripts, independently reconstructed masses and CP from Hermitian products, and tested both right rotations. [Audit](verify410.md) · [output](ind410.log).|
|Is the score reproducible?|Original low effective sample size is exposed in [portal.log](portal.log). [Corrected replay](corrected.log) gives four shifted independent scrambles and retains the unshifted calculation.|
|Can data force emergence?|Every standard above can be supplied by an emergent model if recovered quantitatively. A fundamental metric with the same records ties. No likelihood or parameter credit.|

These are within-session reviews. Independent project Agent B review remains requested. The manuscript stays on hold.

## Reproduce

[ZIP](../../archives/LAW-0410.zip) · [Digest](../../archives/LAW-0410.sha256) · [Manifest](MANIFEST.sha256) · [Clean log](../../archives/LAW-0410-clean.log) · [Workflow](../../../../.github/workflows/law-0410-check.yml)

Verify the digest, unzip and enter LAW-0410. Use Python 3.12 in a fresh environment. **Install all dependencies even when skipping Lean.**

```bash
python -m pip install -r requirements.txt
bash verify.sh
# Python, Z3, interval and independent high-precision checks only
bash verify.sh --skip-lean
```

The full run needs Lean and Mathlib 4.19.0. The [ten declarations](Work.lean) prove scalar and abstract norm steps. The physical interpretation, light-plane proof, SVD inequalities and gauge matching conventions require human review. The deliberately failed source is evidence only. The script verifies twelve logs and the deterministic SVG. Floating logs listed in [verify.sh](verify.sh) allow relative 2×10⁻⁶ or absolute 2×10⁻¹³ drift. The default checks saved optimization witnesses directly. [Search commands](study.md) allow fresh optimization without pretending a nonconvex search must return the same local minimum.
