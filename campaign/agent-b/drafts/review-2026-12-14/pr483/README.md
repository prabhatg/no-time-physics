# Agent B checks for LAW-0223 (#482) and LAW-0224 (#483)

Review: [handoff/review-pr482-pr483-2026-12-16.md](../../../handoff/review-pr482-pr483-2026-12-16.md).

* law224_b.py and law224.out re-derive the shear ceilings, the closure constant, the vacuum tail, the pair-deficit series, the LAW-0224 endpoints and switch values, and compute two new results: the comparability U-statistic projection variance ζ₁ = 1/100 in a flat 4D diamond, and the shear target as a content selection rule. Run with mpmath and SymPy, about two minutes on one core.
* replay-0223.out and replay-0224.out are Lean-free replays. fake-lean.sh stands in for lean and echoes each committed log, so only the non-Lean steps are checked. LAW-0224 passes. LAW-0223 passes every non-Lean step. Its only difference is records/Past.lean, which compiles from a copy of a Mathlib file the stand-in cannot provide. Both study manifests and the LAW-0224 archive hash check.

Labels: these checks are numerical (mpmath at 30 digits) or exact (SymPy). None is a Lean proof.
