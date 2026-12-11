# PROBE-0030 · rehearsal on synthetic studies

`python3 rehearsal/make_synthetic.py rehearsal/out` · no published age is used · ten worlds, 300 draws each, four invented studies from three groups · rerun after the verdict was changed to a bounded model set.

| World | Verdicts | Too-consistent flag |
|---|---|---|
| claim true | PASS 240, MODEL 60 | 0 |
| drift of 3% between kinds | MODEL 261, PASS 27, FAIL 12 | 0 |
| drift of 10% between kinds | FAIL 300 | 0 |
| one model family biased by 4% | MODEL 240, FAIL 56, PASS 4 | 0 |
| ages inherited from the meteorites | PASS 300 | 300 |
| formal uncertainties only, one variant per study | INSENSITIVE 280, MODEL 20 | 0 |
| only one group | INCOMPLETE 300 | 0 |
| variant spread of 8% | MODEL 299, FAIL 1 | 0 |
| Δ wrong by 40 My in every study | PASS 193, MODEL 107 | 0 |
| ratio high early and low late, cancelling in the total | PASS 233, MODEL 67 | 0 |

**Every verdict occurs.**

**What the study cannot see, said before any data:**

- **Ages inherited from the meteorites pass**; only the too-consistent flag reports them.
- **A ratio that is high early and low late is invisible by construction.** Two accumulated totals test the integral only.
- **A wrong Δ of 40 My is mostly invisible** (it raises UNRESOLVED-MODEL from 60 to 107 of 300 and is never attributed).
- **A 3% drift between kinds and a 4% bias of the model family both end mostly as UNRESOLVED-MODEL.** The study registers that the variants disagree about the claim; it cannot say which of the two causes it is.
- **Even when the claim is true, one draw in five is UNRESOLVED-MODEL**, because input-physics variants scatter by more than their formal errors. That is the price of not treating a menu of models as a random sample.
- With one variant per study nothing can be concluded: UNRESOLVED-INSENSITIVE.
