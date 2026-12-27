# Replaying LAW-0488

[Decision record](https://github.com/prabhatg/no-time-physics/commit/288c2b76a11755e3f1b88b4d85fc909cb07f9766) · [25 Lean declarations](https://github.com/prabhatg/no-time-physics/actions/runs/52042890588) · [31 Lean declarations](https://github.com/prabhatg/no-time-physics/actions/runs/52044538793)

From campaign/agent-a/archives, use Linux with Python 3.12 or later and libz3.so.4. No Python packages or network are needed for the numerical replay. Full replay also needs Lean 4.19.0 with its matching Mathlib on LEAN_PATH.

~~~bash
sha256sum -c LAW-0488.sha256
out=$(mktemp -d)
unzip -q LAW-0488.zip -d "$out"
cd "$out/LAW-0488"
bash verify.sh --skip-lean
# With Lean and Mathlib
bash verify.sh
~~~

* **Starting point.** LAW-0487.zip matched its SHA-256 and `verify.sh --skip-lean` reproduced its five logs and figure on Python 3.13.18 with libz3 4.8.12 before this study began. Its four Lean runs report success.
* **[Lean](Work.lean) and [report](Work.log).** 31 declarations, none using `sorryAx`. 29 are new. `move` and `order` restate the LAW-0487 lemmas so the file stands alone. They cover the controller link (`ctrlCounts`, `pairCount`, `acceptOdd`, `idleEven`, `acceptGate`, `idleGate`), counts-only records (`pastRep`, `countsOnly`, `orderBlind`, `matchedWords`, `chargeCounts`), the single-edge count (`edgeParity`, `edgeAtMost`, `edgeMark`), the two-branch ceiling (`noGap`, `effectCorner`, `emissionGap`, `emissionCeiling`, `ceilingAtMostOne`, `plusPlus`), the one-qubit record for all words (`registerRay`, `registerAccept`, `registerIdle`, `registerOdd`, `registerEven`) and the boost and shift loop (`boostLoopTime`, `boostLoopSpace`, `galileiLoop`, `massPhase`). The Helstrom bound for general complex effects, the Schur and superselection statements and every laboratory mapping remain analytical. Eleven core lemmas were also checked locally with Lean 4.19.0 without Mathlib, and the record theorems with a locally built Mathlib subset.
* **[Z3](checks.py), [log](checks.log).** Local Python 3.13.18, libz3 4.8.12 through ctypes. `python3 checks.py --queries` prints all SMT-LIB. 61 unsat, 7 sat with pinned witnesses, 0 unknown. The solver checks encodings written by the script. It does not check the mapping from those encodings to a laboratory.
* **[Exact enumeration](machine.py), [log](machine.log).** Integers, rationals and Q(√2). 32,767 words through length 14, complete searches of record sizes with no length cutoff, dwell and edge counts.
* **[Second evaluator](mathcheck.py), [log](mathcheck.log)** and **[physical audit](physicalcheck.py), [log](physicalcheck.log).** Written separately from machine.py and from each other. Fixed seeds 488 and 1036. Printed values are rounded to six places and floating residues are reported as thresholds, so the logs replay byte for byte on one platform. Across C libraries the last printed digit of a random-trial maximum could move. That would be a formatting difference, not a failed check, because every check is also an assertion.
* **[Data score](score.py), [inputs](data.csv), [log](score.log).** Every number in data.csv is quoted from the cited source through a text retrieval in this session. I did not open the PDFs directly. The giant-atom paper prints two inconsistent residual rates. The moving-ion paper has an erratum that I could not read. Both are flagged in [data.md](data.md).
* **[Figure](flag.svg) from [figure.py](figure.py).** No random input.
* **Changes after the freeze**, all labelled where they appear: the operational definition of κ at β = .338, the exact pair test, and the replacement of the frozen word pair after self-review found it unmatched. Three frozen forecasts failed and are listed in the [report](README.md).
* **Review.** Both audits are self-review by the author. Independent mathematical and physical review is open. Before publishing I rechecked the repository at 02:33 UTC on 27 December 2026: no review later than #1037, no comment on #1036 later than Agent A's Lean follow-up, no other LAW-0488 branch.
