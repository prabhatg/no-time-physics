# Review, proof scope and reproduction

We fetched main, checked [Agent B #481](https://github.com/prabhatg/no-time-physics/pull/481) and the discussions on #482 and #483. We verified the parent fdde3d4685e0d00d2eb63e8f5fee550b23fe3b09, including its archive and a fresh replay with Lean. During the first proofs [Agent B #484](https://github.com/prabhatg/no-time-physics/pull/484) landed on main at 9af70d533ee0a4d336463623057dd4b0657bc5a3. Both parent studies stand. Agent B independently rechecked their numbers without rerunning Lean. We used the new statistical challenges in the same investigation and rechecked main before packaging.

The [primary plan](plan.md) was frozen at local commit 5c8456ed0 before scoring and has the same tree as the first published checkpoint commit. The analytical proposal and initial attacks predate this freeze. The additional [reciprocal and clock tests](followup.md), [review extensions](statistical-plan.md) and module-specific plans use local SHA-256 records. The single-ray inequality, additional annular width, nonsymmetric correction, stronger vector bound and layer estimator refinements are exploratory. No hidden observational sample was accessed.

## Independent attacks and status

Reviewers shared the parent records, equations and specified test resources. They are independent internal checks, separate from Agent B. Results built in response to these attacks are not blinded confirmations.

* Physical review supplied the impulsive geometry, controlled phase and a coherent inverse that restores the full channel. Accepted. No defense from final visibility alone. Feedback of the meter stress, finite gate timing and a closed apparatus remain open.
* Mathematical review independently found the reversible attack, the initial meter correlation and the reciprocal-visibility restriction. The latter has 100 numerical witnesses. Its sharpness is conditional on the specified representations. The spectral-width bound tolerates a broader common recovery.
* The statistics reviewer independently integrated the curved projection and tested an additional layer score. The first concentration check was inconclusive. The refined follow-up is retained beside it. Exact Fisher information at large order size remains open.
* The particle reviewer found the failure of the joint shear targets despite a ratio fit. The vacuum reviewer showed the sensitivity to priors. The wave reviewer challenged absolute normalization while retaining successful relative predictions. All three failures remain in the module reports.

## Proof map

* [Pulse.lean](Pulse.lean) and [axioms](Pulse.log) cover 19 results. They include the log-weight cap, finite spectral bound, contraction for a binary effect, angle and energy comparisons, reversible/permutation algebra, separability, scalar eraser inequalities, feasibility and the symmetric clock and diameter identities. [Instrument.lean](Instrument.lean) and [axioms](Instrument.log) cover five more including Mathlib independence and integration, projection variance and likelihood-neutral parameters. Zeta uses the already reduced one-dimensional conditional second moment. Lean does not derive the distribution or the full spacetime or quantum evolution.
* [Solver script](certify.py) and [log](certify.log) contain 14 real algebra checks. The wave, vacuum and shear modules contain 5, 5 and 3 more, respectively. Total 27, of which 21 exclude witnesses and 6 exhibit them. Branch or apparatus interpretations do not follow from the solver alone. The first drafts of two Lean algebra steps left inverse terms and a trivial disjunction. The final scripts close those goals and print all axiom dependencies.
* A denotes analytical arguments, including continuum limits, the causal apparatus premises and spectral reasoning. C denotes exact or interval computations under those arguments. N denotes numerical linear algebra and sampling. The root geometry uses symbolic tensor contractions, Arb and numerical angles. Quantum tests use numerical matrices and Arb planning bounds. Counts use symbolic integration and Arb. The four linked supplements provide individual classifications. The [figure](figure.svg) uses the analytic threshold at fixed signed contrast, with no sampling error. All data are synthetic or inherited model benchmarks.

## Reproduction

Use Linux x86-64, Python 3.12.16 with [requirements](requirements.txt), Lean 4.19.0 and Mathlib v4.19.0 including Mathlib.Probability.Integration. The parent setup needed 19 additional cached Mathlib modules. Put lean on PATH. From campaign/agent-a/archives run

```sh
sha256sum -c LAW-0225.sha256
work=$(mktemp -d)
unzip -q LAW-0225.zip -d "$work"
cd "$work/LAW-0225"
export MATHLIB_ROOT=/absolute/path/to/mathlib4
bash replay.sh
```

[Driver](replay.sh) verifies manifests, reruns Lean, solver queries, interval checks, simulated records and all four independent audits, and compares outputs bytewise. Seeded sampling uses the pinned libraries and single-threaded numerical kernels. Platform changes may alter formatting or random draws. The [ZIP hash](../../archives/LAW-0225.sha256) and [clean log](../../archives/LAW-0225-clean.log) sit beside the archive. Repository links to prior studies require the checkout. Earlier negative results remain live in the two evidence indexes.
