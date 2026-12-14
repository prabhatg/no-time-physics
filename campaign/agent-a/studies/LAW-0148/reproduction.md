# Replay map

Run `bash replay.sh` in the study directory on Linux. For a shorter algebraic replay run `bash replay.sh certificate`. Both validate the manifest, check the chart reduction, regenerate the direction vectors, repeat the polynomial elimination and run Lean and Z3. Certificate mode reads the saved cochain traces and polarized tables. Full mode rebuilds the cochain programs with assertions and signed integer overflow traps and compares their outputs. It runs several calculations concurrently. The dense rival alone has 10,480,511 nonzero source terms at degree six. Allow several minutes and several GB of memory.

The reference environment uses Python 3.12.16, SymPy 1.14.0, z3-solver 4.15.4, Lean 4.19.0 without Mathlib, GNU C++ 14.2 with C++17, Bash and GNU coreutils. The computations use no random seeds. Python assertions must be enabled. Each run uses an isolated temporary directory. The top-level script also calls the chart replay.

| Evidence | Computation | Limits |
|---|---|---|
| [Inputs](inputs) and [basis export](export.py) | LAW-0147 ambient complex, quartic columns, cubic table and prior control traces | Same coordinate system and geometry. The supplied cubic table remains an input |
| [Directions](data148.py) and [polynomial tensors](tensors.cpp) | All 13 first variations and 91 quadratic coefficients of the constrained family | The analytic order bound and the exact cubic restriction remove higher dependence |
| [Elimination](eliminate.py) and [checks](checks.py) | Integrability, Gröbner reduction, quartic derivatives and three independent choices of continuation | The sign and normalization use the ordered source convention |
| [Alternate contraction](alt.py), [solver](cochain.hpp) and [jet controls](jet.inc) | Compare first and last chart vertices after the two fixed cochains | Resolution and ordered multiplication shared |
| [Rank-seven replay](charts/run.sh) | Regenerate full fourth tensor, restricted fifth tensor, sample and classification | Earlier chart census and exchange assumed |
| [Phase reduction](euler.py) and [derivation](review.md) | Establish the weighted obstruction independently of the numerical linear block | Shares selected earlier traces and the cyclic comparison |
| [Local derivatives](charts/puiseux.py), [discriminant](discriminant.py) | Check the reductions used by the exploratory extensions | Regularity and interpretation of the smooth slice remain analytical |
| [Lean exclusion](Exclusion.lean), [chart](charts/Chart.lean), [valuation](Valuation.lean), [ramification](Ramification.lean) | 18 theorems, including a general exclusion over a faithful integer action under explicit hypotheses | Integer row identities apply after rational projection and clearing denominators. The full cohomology model is not formalized |
| [Z3 exclusion](solver.py), [rival](charts/rival.py), [physical tests](physical.py), [discriminant](discriminant.py) | Real algebraic feasibility, omitted constraints, complex numbers represented by two real coordinates and sharp error controls | Solver domains and assumptions appear in each script |

The order-seven raw logs report only nonzero rows. Each triple gives the coefficients of the basis $1,\theta,\theta^2$ with $\theta^3=2$, before removal of the documented integer scaling. A printed source count in a restricted product counts retained keys only. No floating-point threshold is used. The unused alternative in the rival generator is a fallback for denominator divisibility. The reported dense case varies all nine directions.

The standalone archive includes all executable inputs. It does not require a clone. See the [main report](README.md) for the review ledger and open tests.
