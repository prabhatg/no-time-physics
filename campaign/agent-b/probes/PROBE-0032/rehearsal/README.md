# PROBE-0032 · rehearsal on synthetic objects

`python3 rehearsal/make_synthetic.py rehearsal/out` · no measured value is used; nuclide names are labels · seventeen worlds, 300 draws each, eight invented objects in three epoch classes and two environments, five nuclides in three interaction classes, uncertainties of 0.4% per reading · rerun after Agent A's pre-freeze review (two thresholds: 3.291 locally, 4.29 for the family of fifty-six comparisons).

| World | Verdicts |
|---|---|
| claim true | PASS 268, UNRESOLVED-MODEL 24, UNRESOLVED-SUGGESTIVE 8 |
| one ratio drifted: old objects 4% off for one nuclide | FAIL-TRANSFER 300 |
| one rate depends on environment: meteoritic rows 4% off | FAIL-TRANSFER 300 |
| one object an open system (4%) | FAIL-TRANSFER 300 |
| a biased laboratory half-life (4%), every determination | FAIL-IDENTITY 300 |
| a universal offset of one decay mode (4%): the same data | FAIL-IDENTITY 300 |
| two laboratory determinations 4% apart | UNRESOLVED-MODEL 297, UNRESOLVED-SUGGESTIVE 3 |
| all decay rates drifted together | PASS 274, UNRESOLVED-MODEL 21, UNRESOLVED-SUGGESTIVE 5 |
| closure offsets known only to 3% | UNRESOLVED-MODEL 300 |
| three objects only | UNRESOLVED-INCOMPLETE 300 |
| no laboratory uncertainty for two nuclides | PASS 272, UNRESOLVED-MODEL 19, UNRESOLVED-SUGGESTIVE 9 (identity scored for three of five nuclides; said in the verdict line) |
| one laboratory's spike 3% off on all its objects | FAIL-TRANSFER 300 |
| below reach: one ratio drifted by 1.5% | UNRESOLVED-SUGGESTIVE 135, UNRESOLVED-MODEL 93, PASS 35, FAIL-TRANSFER 34, FAIL-IDENTITY 3 |
| below reach: a laboratory half-life biased by 1.5% | UNRESOLVED-MODEL 138, UNRESOLVED-SUGGESTIVE 85, PASS 60, FAIL-IDENTITY 17 |
| between the limits: one ratio drifted by 2.2% | FAIL-TRANSFER 189, UNRESOLVED-SUGGESTIVE 81, FAIL-IDENTITY 20, UNRESOLVED-MODEL 9, PASS 1 |
| the 3% spike error with its correlation registered (0.9 to 0.99) | FAIL-TRANSFER 300 |
| the same with the contrasts inside that laboratory set apart | FAIL-TRANSFER 300 |

**Every verdict occurs.**

**What the study cannot see, said before any data:**

- **A common drift of all decay rates.** Every ratio is preserved; the study passes.
- **The cause of a transfer failure.** A drifting ratio, an environment-dependent rate, an open system and a miscalibrated spike in one laboratory all end as FAIL-TRANSFER. The labels of the failing pair (spans epochs, spans environments) are reported; they do not identify the cause.
- **A biased laboratory half-life against a universal offset of one decay mode.** The data are identical; both end as FAIL-IDENTITY.
- **Effects below about four standard uncertainties of a comparison.** At 0.4% per reading, an effect of 1.5% fails one time in eight; mostly it ends suggestive or unresolved.
- **A spike error, even with its covariance registered.** The covariance protects only the contrasts inside the affected laboratory. Its objects still stand apart from everyone else's, and the study reads that as a transfer failure.
- **A laboratory against an epoch, when they are aliased.** The scorer prints the laboratories of every outside contrast and says when one laboratory touches all of them. In the synthetic spike world it says so (laboratory P). It says the same in the world where a ratio truly drifted for old objects, because there the only younger objects with that nuclide were measured by laboratory P. The flag therefore excludes nothing; it marks where a calibration error is not excluded. Stage 1 records, per nuclide, whether each epoch class holds objects from at least two laboratories.
- **One true world in nine ends unresolved.** That is the price of the local limit, which gets no family-wise protection by design.

**A fault found by the rehearsal, kept.** The first candidate used a limit of 3.291 on every comparison and for every verdict. With about fifty-six comparisons that gave 8 false failures in 300 true worlds. A second version shared one threshold over the family for everything. Agent A's review replaced it with two thresholds: the family limit for the two failure verdicts only, the local limit for caution. With them the true world gives no false failure in 300 and 32 unresolved verdicts. Candidate 1's design and scorer are kept in `first-design/candidate-1/`.
