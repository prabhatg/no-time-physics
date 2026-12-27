# Replaying LAW-0489

[Decision record](https://github.com/prabhatg/no-time-physics/commit/e832502d614a00b19caa19e1be71b0415e5d8a13) · [28 Lean declarations](https://github.com/prabhatg/no-time-physics/actions/runs/52048080645)

From campaign/agent-a/archives, use Linux with Python 3.12 or later and libz3.so.4. No Python packages or network are needed for the numerical replay. Full replay also needs Lean 4.19.0 with its matching Mathlib on LEAN_PATH.

~~~bash
sha256sum -c LAW-0489.sha256
out=$(mktemp -d)
unzip -q LAW-0489.zip -d "$out"
cd "$out/LAW-0489"
bash verify.sh --skip-lean
# With Lean and Mathlib
bash verify.sh
~~~

* **Order of work.** The decision record was committed before any derivation was checked by machine and before any data value was extracted. Proofs and exact checks came next. Data values were retrieved after the freeze and scored once.
* **[Lean](Work.lean) and [report](Work.log).** 28 declarations, none using `sorryAx`, over any linearly ordered field or any field. They cover the count algebra (`radarRate`, `gammaBeta`, `lorentzFromCounts`, `lostTicks`, `lostTicksGamma`, `composition`, `offsetLoop`), the scale without exchange symmetry (`scaledFromCounts`, `scaledRate`, `twoBeam`, `selfInverse`, `symmetricScale`, `scaleIsRate`), clocks and carriers in a medium (`carrierClock`, `absoluteCounter`, `emissionReciprocal`, `emissionDefect`), closure (`jacobiTie`, `oneConstant`), the gyroscope (`gyroTurn`, `gyroAngle`, `gyroReadout`), the ruler (`twoCarrier`, `sameCarrier`), mass (`carrierEnergy`, `inertia`) and radar (`echoDegenerate`, `twoCarrierDelay`). Work.log is the output of the linked run with full Mathlib. A local run against a partly built Mathlib proves the same 28 and lists fewer axioms for four of them, because fewer instances are in scope. The event tracing, the mapping to laboratory frequencies, the turn for a general constant and the data arithmetic are not in Lean.
* **[Z3](checks.py), [log](checks.log).** Local Python 3.13.18, libz3 4.8.12 through ctypes. `python3 checks.py --queries` prints all SMT-LIB. 37 unsat, 11 sat with pinned witnesses, 0 unknown. The Jacobi case builds the residues of all 1,000 triples of ten generators in exact arithmetic and hands them to the solver. The solver checks encodings written by the script.
* **[Exact enumeration](machine.py), [log](machine.log).** Rationals only. Every carrier is traced between probes moving through a medium. Clocks built from the carrier, absolute counters, emission carriers, the round trip by counting, the two-carrier clock, the Jacobi identity on explicit vector fields for four values of the constant, exact gyroscope turns.
* **[Second evaluator](mathcheck.py), [log](mathcheck.log)** and **[physical audit](physicalcheck.py), [log](physicalcheck.log).** Written separately from machine.py and from each other. Seed 489. The evaluator uses floating point and asserts thresholds. It prints rounded values only, so the logs replay byte for byte on one platform. Across C libraries a last printed digit could move. Every check is also an assertion.
* **[Data score](score.py), [inputs](data.csv), [log](score.log).** Every number in data.csv came through a text retrieval in this session, from the cited source or from a paper that tabulates it. I did not open journal PDFs. Open items are listed in [data.md](data.md).
* **[Figure](readings.svg) from [figure.py](figure.py).** No random input. It reads data.csv.
* **After the freeze**, all labelled where they appear: the split of the weak-clock reading into two charges, the choice of rest lifetime for the negative muon, the electron energy, and the chance of a miss among seven readings. One reading failed the frozen gate and one forecast was narrowed. Both are in the [report](README.md).
* **Review.** Both audits are self-review by the author. Independent mathematical and physical review is open. Before publishing I rechecked the repository at 03:15 UTC on 27 December 2026: #1038 open with no review or comment, no review later than #1037, no other LAW-0489 branch.
