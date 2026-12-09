# PROBE-0008 rehearsal · synthetic values only

Neither file holds a measured value. Both keep the published uncertainties and correlations and replace every central value by an invented one (seed 8): `synthetic-common-h.json` draws all nine determinations about one constant; `synthetic-class-offset.json` then lowers every Kibble balance by 130 parts in 10⁹.

| Synthetic world | Candidate Q / 11.345 | Rival Q / 11.345 | Verdict |
|---|---:|---:|---|
| One constant | 3.35, inside | 0.80, inside | PASS; rival also inside |
| Class offset of −130 | 122.29, outside | 0.80, inside | FAIL-TRANSFER; rival inside |

**What the rehearsal changed.** The first draft required the rival to be outside its region for a pass. In the one-constant world the rival's offset is calibrated as zero within 61 parts in 10⁹, so its forecast equals the candidate's with a wider region and can never be excluded. The requirement was unreachable when the candidate is right. The frozen rule therefore rests the verdict on the control and the candidate, and reports whether the rival is inside and whether the two are separated. This was changed before the scorer was run on the published values.
