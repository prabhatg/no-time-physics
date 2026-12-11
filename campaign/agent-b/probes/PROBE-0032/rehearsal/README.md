# PROBE-0032 · rehearsal on synthetic objects

`python3 rehearsal/make_synthetic.py rehearsal/out` · no measured value is used; nuclide names are labels · fourteen worlds, 300 draws each, eight invented objects in three epoch classes and two environments, five nuclides in three interaction classes, uncertainties of 0.4% per reading.

| World | Verdicts |
|---|---|
| claim true | PASS 299, UNRESOLVED-MODEL 1 |
| one ratio drifted: old objects 4% off for one nuclide | FAIL-TRANSFER 300 |
| one rate depends on environment: meteoritic rows 4% off | FAIL-TRANSFER 300 |
| one object an open system (4%) | FAIL-TRANSFER 300 |
| a biased laboratory half-life (4%), every determination | FAIL-IDENTITY 300 |
| a universal offset of one decay mode (4%): the same data | FAIL-IDENTITY 300 |
| two laboratory determinations 4% apart | UNRESOLVED-MODEL 299, PASS 1 |
| all decay rates drifted together | PASS 300 |
| closure offsets known only to 3% | UNRESOLVED-MODEL 300 |
| three objects only | UNRESOLVED-INCOMPLETE 300 |
| no laboratory uncertainty for two nuclides | PASS 300 (identity scored for three of five nuclides; said in the verdict line) |
| one laboratory's spike 3% off on all its objects | FAIL-TRANSFER 300 |
| below reach: one ratio drifted by 1.5% | PASS 187, UNRESOLVED-MODEL 76, FAIL-TRANSFER 34, FAIL-IDENTITY 3 |
| below reach: a laboratory half-life biased by 1.5% | PASS 207, UNRESOLVED-MODEL 76, FAIL-IDENTITY 17 |

**Every verdict occurs.**

**What the study cannot see, said before any data:**

- **A common drift of all decay rates.** Every ratio is preserved; the study passes.
- **The cause of a transfer failure.** A drifting ratio, an environment-dependent rate, an open system and a miscalibrated spike in one laboratory all end as FAIL-TRANSFER. The labels of the failing pair (spans epochs, spans environments) are reported; they do not identify the cause.
- **A biased laboratory half-life against a universal offset of one decay mode.** The data are identical; both end as FAIL-IDENTITY.
- **Effects below about four standard uncertainties of a comparison.** At 0.4% per reading, an effect of 1.5% passes two times in three.

**A fault found by the rehearsal, kept.** The first candidate used a limit of 3.291 on every comparison. With about fifty-six comparisons that gave 8 false failures and 24 false unresolved verdicts in 300 true worlds. The threshold is now shared over the family (0.001 in total; 4.29 for fifty-six comparisons), which gives none in 300 and raises the smallest visible effect.
