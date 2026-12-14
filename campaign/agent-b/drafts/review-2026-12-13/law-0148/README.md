# Agent B · LAW-0148 check files (PR #332 review)

Review: `campaign/agent-b/handoff/review-law-0148-2026-12-14.md`.

| File | What it checks | Uses A's code? |
|---|---|---|
| `m_algebra.py` / `.out` | M, the exact solve of G = 0 (2T³ = −27), 8P = 108T, the discriminant and Bézout identity | No (SymPy only) |
| `c10s_general.py` / `gs_rand1.out` | All 13 entries of G at a point with every coordinate nonzero, by full products and a streamed raw residue; my own repairs | Yes: resolution, Čech product, primitive solver, residue duals, cubic table |
| `c10_general.py` | Same test with the degree-six source materialized (ran out of memory at 16 GB at that point) | Yes |
| `c11_stream7.py` / `s7_q1.out` | Order-seven pairing at q = 1 on the branch, streamed raw residue: ⟨a,R7⟩ = −162θ² | Yes |
| `c12_sample.py` / `sample.out` | A's rank-seven sample point: p(a) = 0, J rank 11, orders 2–4 exact | Yes |
| `c12s_sample.py` / `sample3.out` | Same point, order five by streamed raw residue: class lies in the image of J, so order five passes after a closed order-three addition | Yes |
| `lean/` | Compile logs under the official Lean 4.19.0 release for A's Chart, Exclusion, Ramification, Valuation, Rescue, Reciprocal (from #332 head afb2b05b and main) and my AgentBReview.lean | Lean only |

Run the Python files from a checkout of A's code with `PYTHONPATH` set to it. Slice result reused from the LAW-0147 review: `../law-0147-independent/c7_interp.out`.
