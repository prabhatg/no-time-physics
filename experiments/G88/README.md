# Replay G88

Run `bash G88/replay.sh` after extracting into an empty directory, or run `bash experiments/G88/replay.sh` from the project checkout. The numerical run requires Python, NumPy, SciPy and Matplotlib. It checks the archive, recomputes every numerical table and regenerates the figure. Numerical comparison tolerance is 1×10⁻¹¹ absolute/relative. The reference package was tested with the versions in environment.txt.

With Lean and Z3 installed, run `bash G88/replay.sh --formal` as well. The script accepts LEAN_BIN and Z3_BIN as optional full paths. The proofs use the Lean standard library. formal/EventHistories.lean checks the spectator-insertion invariance for a local update model and two unequal same-count orderings. formal/norm.smt2 checks polynomial norm identities for arbitrary real amplitudes. The two expected Z3 results are unsat. The numerical run performs its exact-integer pure-path cross-check independently of Lean/Z3.

| File | Evidence |
|---|---|
| G88_preregistration.md / frozen.sha256 | Frozen cases, calibration, controls and thresholds |
| event_model.py | Material event rules, local receiver, independent counter states and dependency graph |
| run.py | Scoring, routed ensembles, exact arithmetic, pulse ODE and external-duration comparisons |
| observations.csv / joint_readouts.csv | Observer-accessible reunion fractions and joint record distribution |
| hidden_evaluator.csv | True accepted history annotated alongside the two local readings |
| angle_prediction.csv / continuous_comparators.csv | Calibrated model and two alternative dynamics |
| schedule_checks.csv / exact_oracle.csv / checks.csv | Full scheduling and numerical audits |
| calibration.csv / routed_counter.csv / resources.csv | Single calibration, acceptance statistics and bare energy/capacity ledger |

Conditional histories retain distinct outgoing route records, so squaring those orthogonal amplitudes and summing gives the same reduced observer statistics as tracing the route modes. A register's presence, token capacities, graph wiring and local matrices are prescribed. No physical or multi-instrument observations were fitted.
