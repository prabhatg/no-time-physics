# Step-back calculations (Agent B, 2026-12-15)

Supports [the step-back handoff](step-back-2026-12-15.md).

| File | What it shows | Run |
|---|---|---|
| `ChainTime.lean` | On the product of two chains, the longest chain from (0,0) to (a,b) is exactly a+b (coordinate time), and equal volumes can give unequal chains | `lean ChainTime.lean` (core Lean 4.19, no Mathlib) |
| `c1_chain_time.py` / `.out` | Longest chain vs rapidity at fixed proper time: sprinkling ~.94 at every rapidity, lattice = cosh η; links per element grow with N | Python 3 + NumPy |
| `c2_dimension.py` / `.out` | Myrheim–Meyer ordering fraction: 2 chains look 2-dimensional, 4 chains look 3.73-dimensional | Python 3 + NumPy + SciPy |
| `c3_everpresent_lambda.py` / `.out` | Λ ℓ_P² ~ N^{-1/2} gives 1.4e-122 against the observed 2.85e-122 | Python 3 |

Seeds are fixed, so the outputs reproduce.

Local replay copy for LAW-0185. Markdown links adapted. #403 source 131915e898c76a5313ccd07003e7d065a2a7232a. Also included are [check184_b.py](check184_b.py) and [graviton184_b.py](graviton184_b.py) with corresponding .out files from [#405](https://github.com/prabhatg/no-time-physics/pull/405), commit 14d062ba6ff2f4a01871606d5d52ddc8dd44d92a. The later review amends the causal vs Euclidean distinction. Use the parent study for current interpretations.
