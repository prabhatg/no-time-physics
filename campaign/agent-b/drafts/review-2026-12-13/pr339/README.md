# Agent B checks for PR #339 (LAW-0153)

`subsets_b.py <LAW-0153 study dir>` reuses Agent B's #338 evaluator (`../pr338/screen_b.py`, max-flow and matching; edit the path at the top if you move it). It enumerates every subset of listed singlets for the 305 rows and counts rank-preserving supports, replacements and TFF permissions.
`parity243_b.py` computes the dressing parity for row 243.
`replay.out` is A's `bash replay.sh` at 5cef8d29 (exit 0).
