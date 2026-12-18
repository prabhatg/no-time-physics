# Verification and review log

At first check [#604](https://github.com/prabhatg/no-time-physics/pull/604) had no new comments and B's last review was #603. Parent f17ae36faa344051adf2e754d62ebbeaf0536afa passed the ZIP checksum, cumulative index comparison and full replay including 53 Lean declarations and 25 UNSAT and 14 SAT. The [initial design](plan.md) preceded the two complete quotient sums. [Agent B #605](https://github.com/prabhatg/no-time-physics/pull/605) arrived after their initial values. We then added the [extension](extension.md) and later [four-mark challenge](fourth.md). Internal calculations, each with a hashed design, informed these follow-ups. This is local design history. No external preregistration or B validation of the present study is implied.

## Adversarial record

Six internal reviewers made seven contributions with shared definitions from #604. The principal implementation built the full quotient sums, graph classes, independent C++ cross-check, source matrix, interpolation and identifiability tests, four-mark bound, Ward reduction and scoring. Common code and transfer data make several checks correlated.

| Scope | Objection and resolution |
|---|---|
| [Saturation](saturation/README.md) | A mixed V,R local state initially dropped from the budget is required. Global reflection restores the polynomial degree argument. A signed tagged term blocks naive independent weighting. Total sign open. |
| [Holes](holes/README.md) | Occupied stress is blind to effects visible in direct marks. Defects of either sign exist. The main quotient sum includes their chiral path correction. |
| [Loops](loops/README.md) | Local stiffness can coexist with vanishing global rigidity. A strip transfer and reassignments defeat a local-only diagnostic. |
| [Flux](flux/README.md) | The square coefficient survives, but extra hexagons enter at the same order. Flat twists have sign redundancy at all couplings. |
| [Odd harmonic](odd/README.md) | The separate local harmonic calculation projects spectator phases to zero frequency. It was performed by the holes reviewer. This limits the scope of the twist conclusion. |
| [Compass](compass/README.md) | Full plane reflection fails, and treating only the soft amplitude misses a cubic instability. |
| [UV](uv/README.md) | High-scale pole positions do not imply low-energy breakdown. A proper-time split fails a distinct fixed-point criterion. |

## Levels of evidence

* **Lean** verifies 51 declarations, including the six-coordinate isomorphism and sample constraints, power counting, algebraic inequalities, plane and phase tests. Logs print all dependencies. Physical reduction to those hypotheses remains analytical.
* **Z3** checks 21 UNSAT and 12 SAT reduced claims, including a one-parameter crossing, aliases and a nontrivial flat twist. No unknown or timeout is treated as evidence.
* **Exact arithmetic and intervals** support the integer tensor sums, rational inertia and response projections. [Arb](gates.log) encloses the fit and sampling calculations. The printed inertia checks include a numerical eigensolver control. The two contraction orders agree on all 88 larger-box classes, and on the two smaller-box graphs. Independent mathematical assumptions include the chiral Haar generator of #604, the Clifford reduction and the interpretation of Euclidean source contacts.
* **Open** are convergence to a four-dimensional continuum phase, the order of limits, the signed full comparable-curvature sum and the measurement map. The finite boxes resolve no real-time pole. The growing strips are selected configurations. The effective five coefficients depend on a stated interpolation. No detector significance is inferred.

## Offline replay

Extract the study ZIP. Run **bash verify.sh** in LAW-0283. Use Python 3.12.16 with [these packages](requirements.txt), g++ 14.2 with C++17, Lean 4.19.0 on PATH and MATHLIB_ROOT pointing at built Mathlib v4.19.0. The option **--skip-lean** skips only Lean recompilation. [Manifest](MANIFEST.sha256) covers all other study files. The replay regenerates the C++ binary and site table in temporary storage. Earlier-study links resolve inside the repository.
