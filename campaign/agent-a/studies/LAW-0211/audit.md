# Review, proof scope and reproduction

Verified [#456](https://github.com/prabhatg/no-time-physics/pull/456), commit 4418be3d890a676b9b7880efd5baba45ff93940e, tree 6b717891fc67559242b16db411e121fe21e1a960 and both cumulative indexes. Verified archive e704c5f935ca59c02a7568b16c07a0b9f70440ff2fd21a0db6ef3f8924f1c28a, replayed from fresh extraction and compared the original files and saved log. [LAW-0210 audit](../LAW-0210/audit.md) and earlier controls remain applicable. No previous checkpoint was edited.

At kickoff main was 9289f56d, with [#455](https://github.com/prabhatg/no-time-physics/pull/455) the latest review and no #456 feedback. [Agent B #457](https://github.com/prabhatg/no-time-physics/pull/457) arrived during the work. Fetched its branch 37be306a and main 4452a4da0da99f2bc625dd99b65b081397563d30, read the [handoff](https://github.com/prabhatg/no-time-physics/blob/4452a4da0da99f2bc625dd99b65b081397563d30/campaign/agent-b/handoff/review-pr456-2026-12-16.md) and [supporting computations](https://github.com/prabhatg/no-time-physics/tree/4452a4da0da99f2bc625dd99b65b081397563d30/campaign/agent-b/drafts/review-2026-12-14/pr456). Agent B's replay excluded Lean. Our local parent and current replays include Lean. Current external review pending.

## Challenge ledger

[Primary forecast](plan.md) and copied generators precede new scoring. The [band test](band-plan.md) follows discovery of three inverse poles. The [refill](completion-plan.md) follows the first clipping results. [Review follow-up](review-plan.md) follows #457. Other dated or scoped hashes belong to each module. Hashes preserve versions. Only the initial Git forecast is in a separate parent commit. All changes after viewing related scores are exploratory relative to the first forecast.

Six independent internal reviewers worked from the shared checkpoint, each able to challenge a premise. Follow-ups from those reviewers address #457. The reviewers' proposals and scripts are distinct from Agent B's external GitHub analysis.

| Attack | Test and disposition |
|---|---|
| Matrix reviewer | [Topological rival](matrix/README.md) escapes the real positive variational theorem. A second kinetic measure is required. The stronger same-shape multi-channel exclusion depends on ideal precision. |
| Spin reviewer | [Dirac](spin/README.md) and [scalar](spin/species.md) reductions overturn the spinless interpretation. Off-shell rivals block a claim of physical collapse. |
| Gravity reviewer | [Dual budget](gravity/README.md) excludes a common scale for all allowed filters at fixed masses. Earlier twelve exact readings still permit unbounded rate on the larger class. [Triplet](decay/README.md) identifies a free quartic coefficient. |
| Measurement reviewer | [Differential probes](records/README.md) remove additive errors, fail gain drift. [Linewidth](records/line.md) leaves hidden damping open. |
| Thermodynamics reviewer | [Finite shells](bath/README.md) expose correlation dependence and correct earlier subset counts. [Curvature](metric/README.md) improves the old contrast, then misses a higher wave test. |
| Color reviewer | [Finite dynamical links](color/README.md) permit screening. Magnetic excitation has an explicit band bound. A simple gauge embedding fails with the exact listed charges. |
| Matrix reviewer on #457 | [Production](collider/README.md) excludes covered benchmarks. No unconditional LEP exclusion from the integrated floor. |

## Formal scope

71 Lean declarations in 14 files. The following namespaces map each result to the precise local statements. No prior LAW proof files are imported.

- Optical current and QFT use [Optical](Optical.lean) shared, average, retention, opticalAtom, budget, drift, [Physical](Limit.lean) moment and projected, [Response](Response.lean) sameFloor, threshold, differs and smooth, [PointProbe](matrix/Probe.lean) divergence, necessary, bf, twoChannel, links and reciprocalChord.
- Gravity and vacuum use Physical.noRateEstimator, Response.refill, [StressRate](gravity/Density.lean) rationalLower, interval, optimum, blind, chargeSlack and dual, [Metric](metric/Metric.lean) zero, slope, quartic, fixed, support, newton and conflict. The real no-estimator implication assumes the growing, equal-reading sequence. Its construction and the 11.7-billion-fold finite example remain in [the parent study](../LAW-0210/gravity/README.md).
- Particles, scattering and charges use [Singlet](spin/Spin.lean) determinant, angular, current and taper, [Scalar](spin/Species.lean) current, annulus and angular, [Collider](collider/Limits.lean) signal, omitted and impossibleSplit, [Box](decay/Box.lean) ward, restored and null.
- Clocks, distance and measurement use [Exchange](records/Exchange.lean) common, relay, bias, indist, ray, slots and loss. Statistical mechanics uses [Bath](bath/Shell.lean) read, gauge, falling, covariance and aggregate.
- Strong and nuclear use [Flux](color/Flux.lean) triality, shells, reservoir, mixed, bounds and iterate, [Embedding](color/Embedding.lean) actual, pack, promoted, boundary, residues, tower and partners.

P covers only stated Lean hypotheses and consequences. C covers Z3 real or discrete query domains, exact polynomial identities, rational counting, interval signs and enclosures for prescribed formulas at fixed inputs. N covers sampled records, mpmath cross-checks, plots and empirical comparisons. The spectral, contour, angular, form-domain, physical matching and experimental interpretations are analytical arguments with the indicated checked pieces. Printed decimal precision omits model and empirical uncertainty unless explicitly included. Initial code debugging included widening the slivers for interval arithmetic, guarding the zero threshold by subdivision, using actual identity of endpoints rather than uncertain ball equality and correcting Mathlib names. The coarse threshold iteration and failed controls remain in the logs. No full dynamical field theorem is claimed.

## Clean replay

Linux x86_64, Lean 4.19.0 with matching [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) and pinned dependencies, Python 3.12.16 and [requirements](requirements.txt). Use an initialized Mathlib checkout and the [parent cache instructions](../LAW-0210/audit.md). The external toolchain is not vendored. Set MATHLIB_ROOT to that absolute directory and ensure lean on PATH is 4.19.0. In a clean Python environment run from the archive directory

```sh
sha256sum -c LAW-0211.sha256
d=$(mktemp -d)
unzip -q LAW-0211.zip -d "$d"
python -m pip install -r "$d/LAW-0211/requirements.txt"
bash "$d/LAW-0211/replay.sh"
```

The [driver](replay.sh) verifies the manifest and forecast digests, runs proofs and exact checks, then compares three independent groups of output files in parallel. Scripts reuse the parent arithmetic and generators contained here. Historical links point into the repository. Investigate any byte difference before accepting a changed runtime. See the [clean log](../../archives/LAW-0211-clean.log), [next test](next.md) and [all ten sectors](joint.md).
