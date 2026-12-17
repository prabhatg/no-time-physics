# LAW-0201 · Can a common light cone hide the loss of charged matter?

**Yes, in a specified Gaussian model.** A neutral composite can recover unit speed while every finite-energy charged signal in the tested unsubtracted observables disappears. The obstruction already follows from the soft photon pole. It survives adding a bare Maxwell term. Reference energy is decisive here. A renormalized charged mass and the dressed two-charge continuum remain open.

[Main argument](band.md) · [Lean](Joint.lean) · [Z3 and intervals](band.log) · [Ten sectors](joint.md) · [Adversarial review](audit.md) · [Next](next.md) · [Previous](../LAW-0200/README.md)

[Agent B’s review of #436](https://github.com/prabhatg/no-time-physics/pull/437) separated long-wavelength successes from failures at the cutoff. This study tests whether one matter response can produce charge, binding and gravity while supporting positive states. It also changes how the regulator counts volume. No tested realization passes all gates. These are theoretical model results with synthetic records. No empirical discovery or completed unification is claimed. The manuscript stays on hold.

## Strongest constraint

**Proved finite algebra, certified constants under an analytic path bound.** Let a be the common space and time lattice pitch and E an energy visible in a unit charged propagator closed by a fixed Wilson reference, or in the unresummed neutral bubble. Use nearest-neighbor scalar probes of a Gaussian gauge field without feedback, positive bare mass squared or zero, and transverse covariance at least e²/X for lattice Laplacian X. The Wilson phase of each entire path is retained. Then

    aE ≥ −¼ log[1−⅜(1−exp(−e²/32))].
    If 16aE ≤ 1, then e² ≤ 1024aE.

At e²=1/8 the energy floor exceeds 1.498 at a=2⁻¹² in units of the nominal constituent mass. The reason is simple. The largest four-dimensional lattice momentum squared is 16/a². Even a pure massless pole therefore charges a minimum action for current on each unmatched link. Swapping two turns exposes unmatched links often enough to force exponential decay. [Transfer proof](transfer/README.md) and [finite-band extension](band.md) give the hypotheses, stopping argument, gauge constraints and exact inequalities.

At equal pitches an independently tuned average-bubble resummation still admits a unit-speed pole for both rest inputs. At fixed spatial pitch with time alone refined, [108 recoil tests](transfer/cost.log) instead give speed below .032 at P=2, including the nominally localized volume by a period-independent bound. A dressed threshold was not measured. Thus a good neutral dispersion alone is a weak test of unification. The next observable should cancel identical reference costs before testing mobility.

## What one matter spectrum fixes

| Test | Outcome and status |
|---|---|
| [Signed masses](kernel/README.md) | **Certified conditional exclusion.** Two complex scalars and one Dirac give Z=2B and cancel the flat vacuum term. With finite minimal induced 1/G the high-frequency photon contact is 2πG. The resolved Dirac cut integrates to zero but has a strictly positive inverse moment, forcing negative weight. |
| [Stress](gravity/README.md) | **Certified conditional exclusion.** The photon fixes the quadratic tensor inverse at specified curvature coupling. Even changing that coupling cannot restore positivity of the joint trace and scalar density. |
| [Physical mass and common vertices](positive/README.md) | **Certified two-point alternative.** A revised form factor preserves positive cuts and four subtracted changes within 1.303 parts per million after soft calibration. At minimum tensor stiffness 3/G=2π/C−8π/e² with C the high-frequency contact. Interacting vertices and vacuum cancellation remain unproved. |
| [Calibration rival](rival/README.md) | **Certified counterexample.** Eight exact combined readings allow a smooth positive spectrum with more than 22 times the total weight on every baseline. No finite upper bound follows. The gravitational relation needs a high-frequency measurement or other input. |
| [N=2 supersymmetric action](ward/README.md) | **Proved algebra and certified one-loop test.** Positive physical cuts, Z=2B and matched flat cancellation coexist after subtraction. The neutral scalar stays massless and its auxiliary generates the wrong sign for the fitted attraction. The leading separate two-flavor deficit is only .00009895. Splitting the multiplet exposes scheme and frame dependence. |

## Long wavelengths and counted geometry

![The pre-recoil binding error shrinks while the measured shear and mixed gradients separate](figure.svg)

**Certified finite test.** An independent slope calculation predicts both W²-scaled pre-recoil binding errors within .9% at W=64. The [Richardson intervals](rate/README.md) for W=32,64 are [.99997383,.99997407] and [.99983613,.99983931]. The finite comparisons support inverse-square scaling. They do not prove the extrapolated limits.

**Proved volume algebra and certified gradient test.** Replacing stretched links by [integer cell counts](counted/README.md) at fixed proper pitch makes a constant per-element vacuum contribution respond in the required 1:3 ratio to lapse and volume-scale variations. A single counterterm cancels it. The shear and mixed responses now have opposite signs in all 42 comparisons. Only one agrees with the Einstein ratio −1 within 1%, and that match fails on the longer profile. The unshifted abrupt mesh loses a finite fraction of transmission per interface as the strain shrinks. A bound forces the ratio toward zero at fixed pitch for sufficiently separated steps.

**Certified records.** A [relative quantum packet](order/README.md) can recover the cover delays given a supplied differential phase and costly coherent measurement. In disjoint forward tests duration passes 1/8 and radar 0/8. Each finite order admits changes of time or distance separately. A fundamental metric with the same records remains allowed in every sector. [Chiral walls](chiral/README.md) retain an electrically visible partner. [Long-range dressings](compact/README.md) distinguish mere charge overlap from mobility and force.

## Replay and interpretation

[Archive](../../archives/LAW-0201.zip) · [SHA-256](../../archives/LAW-0201.sha256) · [Clean log](../../archives/LAW-0201-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt)

Use Linux x86-64, Python 3.12.16 with the pinned packages, Lean 4.19.0, g++ 14.2.0, Bash and GNU core utilities. With both archive files in a new directory run

```sh
sha256sum -c LAW-0201.sha256
unzip -q LAW-0201.zip
python -m pip install -r LAW-0201/requirements.txt
bash LAW-0201/replay.sh
```

**Proved** denotes Lean-checked statements. **Certified** denotes exact rational or integer checks, SMT and rigorous interval enclosures of specified quantities. Continuum identities, path estimates and model reductions are supplied as mathematical arguments. They are not fully formalized. **Numerical** includes exploratory proposals and inherited simulated clicks. They supply no empirical evidence. See the [audit](audit.md) for scope and failure records. The checkpoint reruns the finite tests here and hashes inherited inputs, including the earlier gap tables. Prior checkpoints contain their original generation runs.
