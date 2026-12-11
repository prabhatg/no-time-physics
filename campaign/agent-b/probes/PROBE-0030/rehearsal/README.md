# PROBE-0030 · rehearsal on synthetic studies

`python3 rehearsal/make_synthetic.py rehearsal/out` · no published age is used · ten worlds, 300 draws each, four invented studies from three groups.

| World | Verdicts | Too-consistent flag | Formal errors alone would have flagged |
|---|---|---|---|
| claim true | PASS 298, INSENSITIVE 2 | 7 | 14 |
| drift of 3% between kinds | PASS 283, FAIL 16, INSENSITIVE 1 | 0 | 212 |
| drift of 10% between kinds | FAIL 297, INSENSITIVE 2, PASS 1 | 0 | 300 |
| one model family biased by 4% | PASS 241, FAIL 57, INSENSITIVE 2 | 0 | 279 |
| ages inherited from the meteorites | PASS 300 | 300 | 0 |
| formal uncertainties only, no variants printed | INCOMPLETE 300 | 0 | 0 |
| only one group | INCOMPLETE 300 | 0 | 0 |
| variant spread of 8% | INSENSITIVE 293, PASS 7 | 21 | 277 |
| Δ wrong by 40 My in every study | PASS 299, INSENSITIVE 1 | 2 | 32 |
| ratio high early and low late, cancelling in the total | PASS 299, INSENSITIVE 1 | 2 | 17 |

**Every verdict occurs.**

**What the study cannot see, said before any data:**

- **A drift of 3% between the two kinds of clock passes** in 283 of 300 draws. The study is blind below several percent.
- **A bias of 4% shared by the whole model family** passes in 241 of 300.
- **Ages inherited from the meteorites pass**; only the too-consistent flag reports them.
- **A wrong Δ of 40 My is invisible.**
- **A ratio that is high early and low late is invisible by construction.** Two accumulated totals test the integral only.
- With formal uncertainties alone the same data would often fail: the model term decides the verdict, and it was fixed before any age was read.
