# Verification map

[Frozen design](https://github.com/prabhatg/no-time-physics/commit/f8f34fda37df4961ece47eb37d4a6ad408dcfcf0) · [Environment](environment.txt) · [Payload manifest](MANIFEST.sha256) · [Review](review.md)

From the extracted LAW-0125 directory run

~~~bash
bash verify.sh
~~~

This checks every payload hash, copies only the inputs including the preserved development timeout into a temporary directory, validates the design digest, rebuilds the results, compares standalone and Python Z3 statuses, checks Lean and verifies the hashes again. The manifest omits itself. Output bytes can differ across library and font versions. For other environments run bash simulate.sh in a disposable copy and use the numerical checks and exact statuses. No random sampling.

| Code | Result and scope |
|---|---|
| [bounds.py](bounds.py) | [35 even sizes](counts.csv), [algebraic cases](bounds.log). Exact pointwise count inequalities, rational-plus-square-root checks for small cases and 80-digit binomial evaluation for the large family. The 1024 case is a mathematical scaling test. |
| [rail.py](rail.py) | [Rail modes](rail.csv), [time grid](motion.csv), [interval averages](windows.csv). Independent sine solution of the uniform rail and direct exponentials at d=3. Energy, current, echo, reciprocal amplitude and normalization errors below 1.5×10⁻¹⁴. The raw column sums eigenvectors separately. Use the adopted column for unresolved cases. |
| [precision.py](precision.py) | [180-digit central roots](precision.log). Checks both halves of the positive near-zero eigenmode, its residual and splitting inferred by bipartite symmetry. The proof covers all modes. |
| [instrument.py](instrument.py) | [Ledger](ledger.csv), [phases](phase.csv), [local signs](local.csv), [charge](charge.csv), [fields](field.csv), [rivals](attacks.csv). The attack table uses the declared eligible branches. The wrongFeed column reproduces all ideal counts only with a supplementary source when the stake is empty. |
| [lifted.py](lifted.py) | [Sparse checks](lifted.csv) for copy and fixed policies at 0, 2 and 4 positive word parities. The 50×256×9 basis retains four A and B bits and the full load range. Stake, battery and receiver charges are determined on this sector. A compressed real-axis preparation reproduces V and the relation to A. It does not propagate the entire ladder tensor or an independent rotor continuum. The code exponentiates the ungauged sparse matrix and separately evaluates the two scalar paths. Maximum difference 3.26×10⁻¹⁴. |
| [solver.py](solver.py) | [43 SMT-LIB queries](queries.smt2), [named output](solver.log), [standalone output](standalone.log), [witnesses](witnesses.csv). Discrete and real solver domains are explicit. The hidden channel rules assume the specified couplings. Exact algebraic model weights are rechecked before decimal export. |
| [figure.py](figure.py) | [Figure](motor.png). Left panel shows the first ten size rows. Right panel uses an exploratory finer grid at d=3 for illustration. |

[Rail.lean](Rail.lean) proves 15 statements including path crossing, pre-reset order, scalar Jacobi recurrence uniqueness at fixed endpoint, reflection implications, window arithmetic and charge constraints. [Majority.lean](Majority.lean) proves ten including both integer count minorants, finite summation, moment identities and the pointwise shifted-square bound. [Rail dependencies](Rail.log) · [Majority dependencies](Majority.log). No placeholders or user axioms. Cleared-denominator lemmas admit scaled rational interpretations. Lean does not derive complex spectral decompositions, microscopic couplings, high-precision roots, field transfer or probability calibration. Those steps are analytical, algebraic or numerical.

Z3 returned 37 exclusions and six satisfiable witnesses. An early combined nonlinear query for the four-count lower bound timed out at 20 seconds. [Preserved run](initial-timeout.txt). The final version proves the linear moment inequality for arbitrary probabilities and checks its algebraic calibration, attainment and comparison separately. No unknowns in either final solver run. Development proof tactic failures were resolved before verification. Prior LAW-0124's 54 entries also replayed exactly.
