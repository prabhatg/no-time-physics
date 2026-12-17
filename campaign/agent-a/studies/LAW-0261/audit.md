# Review, assumptions and replay

Started from #558 at 9c3c8f63c4803fc6f3508ea652878650db1237c6 after checking #557, the #556 follow-up and the #558 threads. Main was behind. [B #559](https://github.com/prabhatg/no-time-physics/blob/f3ed3d0978c4d5759e7ed67b6a885f98c6384ed2/campaign/agent-b/handoff/review-pr558-2026-12-17.md) arrived during the study. B independently replayed the previous checkpoint without Lean and confirmed the local torsion correction. B has not evaluated this checkpoint yet. The [original design](plan.md) and initial inputs have their own Git commit. The [split test](split.md), [nonlinear test](nonlinear.md), [review response](review.md) and subfolder protocols have local hashes. The latter are exploratory extensions. The single branch became the preferred baseline after initial paired tests and B's new review.

## Independent attacks within Agent A

All six reviewers shared the parent study and repository. The spectrum and entropy results were then reused explicitly in follow-ups. None is an independent experimental validation.

| Challenge | Decisive record | Disposition |
|---|---|---|
| Can a hard leg remove the 65 TeV barrier? | [Spin, Ward, finite boxes](spectrum/README.md) | Yes in a simplified model. Inclusive rate open |
| Is the reservoir smooth? | [Independent linear modes](resonance/README.md), [nonlinear plane wave](turn.md) | Fails for specified data. Three-dimensional fate open |
| Can one sector imitate two? | [Fixed slope and rematched cases](single/README.md) | Pivot can be restored. No symmetry protection |
| Is Δ=.060 resolved? | [Late entropy transfer](entropy/README.md) | No. The history matters |
| Can the same phase supply cold matter? | [Cosine and flattened top](angle/README.md) | Ordinary case fails with inherited noise. Modified potential costs tuning |
| Can baryons account for the missing mass? | [Portal, sphalerons and pions](portal/README.md) | Trial fails CP and heat budgets. Equal processing is essential |

## Parameter accounting

Count the calibrated single branch with h=0 as G, b, ℓ, Q, condensate normalization S and one carrier mixing, six continuous parameters before three calibrations to power, tilt and pivot. Include at least one thermal coefficient c as a seventh modeling input when varying the thermal response. Setting h free adds one, a duplicate adds Q′, S′, mixing and the relative gauge matching condition unless supplied by symmetry. h′ is set to zero. Count the portal's two masses and four coupling magnitudes divided by Λ² plus one phase as seven additional microscopic degrees before the equalities imposed in the example. Reheating distributions, stellar physics, the pressure closure, matching terms and the assumed f relation are further inputs. A log-window fraction is no prior probability.

The [single-sector loop test](single/README.md) reduces the chosen shell correction relative to the slope from 13.90 to .531. A one-percent determination would need control at 1.88% of the latter correction. The finite vacuum terms remain unprotected. Independent outputs to challenge include the scalar pole and strength, running, photon response and radiation. No abundance was used in the pivot calibration. The portal mass ratio and trial phase detuning use the target abundance as inverse problems, not predictions of it. No raw empirical likelihood, posterior or joint probability across the [separate comparisons](joint.md) is claimed.

## Reproduction

Use Python 3.12.16 and [versions](requirements.txt), Bash, GNU core utilities and g++ 14.2 on x86-64-v3. Put Lean 4.19 on PATH and set MATHLIB_ROOT to built Mathlib v4.19.0 with its Lake packages for full verification. Run inside the extracted study directory.

    bash replay.sh
    bash replay.sh --skip-lean

Both verify hashes and compare generated text. Full replay additionally compiles all Lean files and compares axiom reports. Scripts run in parallel. Floating text may depend on toolchain and platform. [Clean replays](../../archives/LAW-0261-clean.log) · [ZIP checksum](../../archives/LAW-0261.sha256). The sources, fixed tables and generated records are included. Links to earlier studies are for provenance only.

Proofs cover explicit implications. The solver checks cover their stated encodings. Arb controls the numerical enclosures of selected analytic comparisons and input boxes. No verification of the nonlinear continuum limit or a full cosmological evolution is claimed. The first split solver test of a very hot failed branch ended with a residual massive species above tolerance. Phase factors below .01 in the split stress now run to a nominal 50 GeV instead of 200. A negative roundoff residue in an empty radial cell had caused a spurious entropy dip on coarse grids. The diagnostic now uses the nonnegative occupation for entropy and retains the signed residual for conservation. The original cases pass both accuracy settings. Peak temperatures and the late nonlinear profiles converge more slowly than integrated radiation. Missing modes, thermalization, decoherence, weak and strong rates and backreaction dominate the error.
