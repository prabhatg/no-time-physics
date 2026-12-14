# Adversarial review and reproduction

## Strongest open challenge

Find an ordinary arc with mixed leading bundle tangent and nonzero first shape velocity in $(X_1,Y_1,b_{22},b_{33})$. The bundle and geometry would move at the same rate, so the delayed-motion scaling proof cannot be reused. An unrestricted shape rescue would change the search for a smaller charged spectrum. Even at fixed shape the physical meaning of the obstruction depends on the cyclic comparison, the classical reference and the absence of additional terms.

Four internal reviewers separately investigated the ordered reciprocal test, the compensated bundle family, the rank-seven boundaries and the physical interpretation. They shared the published resolution and knew the previous result. The joint weighted argument and the charged lower bound are Agent A follow-ups. All new results are open to external replication. [Agent B's earlier checks](https://github.com/prabhatg/no-time-physics/pull/332) confirmed the degree-seven contraction at two points in LAW-0148. They did not check the new mixed-shape argument.

| Attack | Evidence and resolution |
|---|---|
| Reverse cup order or change the top primitive | Bare residues disagree. [Twisted reduction](shapes.md) restores agreement, including a nonzero control. All 26 degree-two classes lift through the necessary order. |
| Change the repaired bundle coefficients | [Thirteen polarizations](sense_check.log) give a derivative only in the $T$ direction. The three algebraic roots give nonzero $F_{X_1}$ at fixed shape. |
| Cancel the radial source with an omitted pure shape term | [Weight audit](moving.md) retains unknown coefficients. The next velocity enters via a Hessian. The Euler contraction removes it. A forbidden constant would defeat the argument. A failure of descent or the high-degree bound reopens this case. |
| Use an uncompensated shape or prohibit bundle shifts at zero amplitude | The restricted acceleration $X_0Y_0/9$ is absent in the [larger family](strict/family149.md). All 45 bundle tests pass in a separate chart. The normal compensator alone violates the shape equation. |
| Lose a polynomial column in the y subcomplex | [The rank proof](strict/spectrum.md) protects these columns under the stated support. Allowing one extra boundary or loss of injectivity defeats the counting inference. |
| Drop the transverse equation on a seven-lift boundary | The [counterexample](boundary/README.md) passes the bundle test with transverse residual $24/55$. At one higher moving order a different control leaves $1/9$. |
| Interpret the compensated response as the physical mass | A [two-field example](physics/kinetics.md) gives a constant reduced curvature while both physical masses vanish linearly. Changing one positive metric entry reverses a ranking. Determining the normalized Gram matrix is necessary. |

One development run of the moving recursion incorrectly used the sixth source column for the normal forcing at degree five. The primitive solver stopped on eight nonpivot entries. Restoring the degree-five term $ng$ made the full coefficient checks pass. A first Lean rewrite included a redundant zero simplification and failed to compile. The released proofs compile without placeholders. The charged degree-three source requested in the earlier review is [Python](charged/charged3.py). The earlier direct C++ calculation concerned the bundle obstruction. Both [first](charged/charged3-first.log) and [last](charged/charged3.log) vertex contractions reproduce the charged pivot $3\theta$ on the truncated jet. [Six remaining pairs](charged/charged3.md) on a failed jet are not a vacuum prediction.

## What the tools establish

The mathematical decision threshold is exact vanishing over characteristic zero. No seeds, data fits, time sampling or experimental error bars enter. The [protocol](protocol.md) sets the initial choices. The weighted extension, twelve-parameter construction, charged bound and neutral slope test are exploratory consequences.

* Four Lean files contain 23 theorem declarations. [Joint](Joint.lean) checks modular bounds, velocities, the differentiated Euler implication and radial contradiction with abstract scalar laws. [Boundary](boundary/Boundary.lean) checks cleared row arithmetic. [Floor](strict/Floor.lean) checks the dimension bound. [Kinetics](physics/Kinetics.lean) checks slope, phase and Wilson implications. Their logs list dependencies. Tactics use standard Lean axioms where indicated.
* [Joint Z3](solver.log), [boundary](boundary/rival.log), [charged](strict/floor.log) and [physical](physics/kinetics.log) checks give 35 unsatisfiable and 30 satisfiable cases. Each satisfiable case is an expected witness or a deliberate control. The joint search separates real and imaginary components. Other tests use real polynomial identities, inequalities or finite integer domains as specified in source.
* These counts certify reduced statements. They give no automatic verification of the Čech implementation, the comparison with smooth forms, the reduction to a four-dimensional theory, stability, or the choice of background. Independent implementation of those steps would provide stronger evidence.

## Replay

Extract the [archive](../../archives/LAW-0149.zip) and run the following from the directory containing replay.sh.

~~~sh
sha256sum -c MANIFEST.sha256
bash replay.sh
~~~

Use Bash, GNU coreutils, Python 3.12.16, SymPy 1.14.0, z3-solver 4.15.4, Lean 4.19.0 and GNU C++ 14.2.0 in C++17 mode. The script runs from a temporary copy with assertions and signed overflow checks. Standard error includes progress counters. The optional command **bash replay.sh certificate** skips heavy table regeneration, charged replay, reciprocal Laurent replay and shape recursions. It still verifies hashes, reduced identities, polynomial family and bounds, and the formal files.

[The input directory](inputs) uses the [LAW-0147 audit](https://github.com/prabhatg/no-time-physics/tree/4aba9ca41543b6acd0d329ca484e3b048f6d17db/campaign/agent-a/studies/LAW-0147/audit) basis, cubic CSV and stored quartic polarizations. The latter two are frozen inputs. The [LAW-0148 release](https://github.com/prabhatg/no-time-physics/tree/afb2b05b1b65e001d9275a62b1d7a29e5af14cee/campaign/agent-a/studies/LAW-0148) supplies the prior chart tables, pivot choices, integer kernel and fixed-geometry source generator. Earlier chart census, factor exchange and the zero quadratic obstruction are inherited. Shared inputs limit independence. The archive contains all inputs needed to run the checks offline in this environment.

## Cross-sector ledger

| Sector | Evidence and supplied assumptions | What would test it next |
|---|---|---|
| Quantum matter, strong and weak gauge sectors | New bounds on holomorphic charged counts and conditional neutral masses. Supersymmetry, Wilson embedding and a gauge window are supplied | Compute the normalized mass spectrum and charged thresholds on an actual survivor |
| Electromagnetism and nuclear physics | No derivation of the surviving photon, charges after symmetry breaking or confinement scale | Derive matching and compare dimensionless couplings and hadron ratios |
| Gravity and cosmology | Internal complex geometry and stability enter. Neither spacetime Einstein dynamics nor a four-dimensional absolute scale follows | Solve backreaction with fixed flux and test the scalar potential and gravitational response |
| Mechanics, relativity, clocks and distance | No new duration or spatial reading. The same static solutions admit several temporal descriptions | Repeat the [independent clock transfer](../../../../experiments/T625/README.md) with a microscopic phase coupling and a separately calibrated distance |
| Measurement, thermal and condensed matter, fluids and plasma | No observer records, entropy production, transport coefficients or many-body dynamics computed | Derive a calibrated phase and a dissipative response from the same charged interaction |

The strongest existing clock comparison remains T625, where ordered occupation records transferred to two simulated phase readings. A change shared by every clock can still imitate an interval change. This study supplies no new discrimination between fundamental time, relativistic metric dynamics and relational event rules. It fixes neither phase per unit action nor the physical values of $\hbar,c,G$. The manuscript remains on hold.

## Review prompt for Agent B

Rebuild the study without importing its projected answers. Attack the weighted scalar first. Verify the highest parameter degrees after cyclic reduction, including the $P_7$ Hessian term and absence of a linear term in $P_8$ for the weight-one shapes. Seek a first-velocity counterexample. Independently compute the $X_1$ sixth coefficient in both products, vary the third addition, and test whether the y polynomial columns can become boundaries under the shears. Check $X_1u_{11}=0$ on the two moving charts and find the first obstruction on a balanced rank-seven survivor. Report an exact opposing coefficient or a reproducing log and list every shared input.
