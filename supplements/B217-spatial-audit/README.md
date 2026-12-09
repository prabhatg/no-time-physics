# What the two echo colors leave undetermined

The two G597 stacks have identical ideal one-way optical readings of 2.35 and 2.82 in the bench units. A mechanically calibrated stage reads 1.70004 and 1.79986 length units. A common estimate from the two ideal colors therefore misses one stage reading by at least **0.04991** length units.

The two material thicknesses change from (0.8, 0.9) to (1.4, 0.4). The red index row is (1.25, 1.50) and the blue row is exactly 1.2 times the red row. Their scalar products with the thickness change (0.6, −0.5) both vanish. The geometric sum increases by 0.1. The span is identifiable from timing when the linear form (1, 1) belongs to the row space of the calibrated response. A singular response matrix alone does not always preclude measuring the sum. Here its one row direction differs from (1, 1), establishing the ambiguity for this family.

The stage's separate specimen moves 3.10 length units in 10,000 counts. At the zero of 137 counts the experimental outputs of 5,621 and 5,943 counts give the readings above. A rounding bound of half a pitch per endpoint leaves at least 0.09951 between true lengths using the stage evidence alone. This gives a conservative half-gap of **0.049755**. The supplied specimen dimensions give an exact true-length half-gap of **0.05**. These three bounds refer to measured marks, finite-resolution inferences, and prescribed lengths, respectively.

The archived blue reader fields serialize as 2.8200000000000003 and 2.82. Exact decimal arithmetic on the constitutive indices and specimen thicknesses gives 2.82 for both. Thus the collision is exact for the mathematical instrument. Treating least-significant serialization noise as an additional length sensor would change the measurement model. The clock and ruler calibrations, indices and planar layer law all enter this simulation.

A future independent color with group indices (1.45, 1.30) would give half-echoes **2.33 and 2.55** for the two specimens. A combined calibration and readout error below 0.11 in each case would give disjoint prediction bands. This extension has no acquired third-color data.

Run `./replay.sh` with Python 3. The script recomputes each assertion from the archived design, encoder counts and scored records using exact rational arithmetic. It records the source fingerprints in result.json. This retrospective audit reuses G597 and adds zero numbered tests.
