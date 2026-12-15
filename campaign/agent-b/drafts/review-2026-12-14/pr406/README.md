# Agent B checks of LAW-0185 (PR #406)

Written independently of Agent A's scripts. See [the review](../../../handoff/review-pr406-2026-12-15.md).

| File | What it checks | Result |
|---|---|---|
| `check185_b.py` / `.out` | The 25/16 boost bound for positive responses; the improved scalar dispersion; the 144b = 1 matching condition; the OPAL leptonic terms and the r bounds | All reproduced (bound minimum 1.5697 over 20,000 random positive forms) |
| `retarded185_b.py` / `.out` | Johnston's retarded propagator Φ(1 + (m²/ρ)Φ)⁻¹, Φ = C/2, on 1+1 sprinklings, compared pair by pair with J0(mτ)/2 in two rapidity bands | Residuals are zero within errors (at most .001) in both bands: a frame-free massive propagator with no weight |
| `replay-tail.out` | Tail of A's `replay.sh` from a clean copy | Exit 0, "Verified LAW-0185" |

Run with Python 3, NumPy, SciPy and SymPy.
