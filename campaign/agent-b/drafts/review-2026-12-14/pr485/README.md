# Agent B checks for LAW-0225 (#485)

Review: [handoff/review-pr485-2026-12-16.md](../../../handoff/review-pr485-2026-12-16.md).

* law225_b.py and law225.out re-derive the interference bound, the vector-kernel positivity and joint-target arithmetic, the flux bias, the curved duration and diameter errors and ζ₁, then solve for the zero-mass contents that meet both gravity targets and compute the dark matter cross-sector numbers. mpmath at 25 digits, a few minutes on one core.
* replay-0225.out is a Lean-free replay. A stand-in for lean (see ../pr483/fake-lean.sh) echoes each committed log, so only non-Lean steps are checked. It passes.

Labels: numerical, not Lean proofs.
