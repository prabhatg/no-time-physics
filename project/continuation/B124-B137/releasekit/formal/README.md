# Ordered clock updates, indistinguishable records and signed action

These post-scoring checks establish three algebraic statements used to interpret the numerical experiments. They leave the detector calibration, simulated path probabilities, mechanical constants, and the action-to-phase conversion as inputs.

| Claim | Exact check | Physical hypotheses |
|---|---|---|
| Reversing the occupied-site tilt reflects x and preserves y and z on every finite contact history. | Z3 checks one Rodrigues update for arbitrary components. Lean checks that a one-contact relation propagates through any finite sequence. | Right-handed rotations, axis in the xz plane, the same signed tilt reversed at every occupied contact, and an initial spin invariant under x reflection. |
| A common accessible record cannot give both distinct exact readings. A reading within 0.01 of both B118 z values is impossible under the stated numerical enclosures. | Lean checks the exact record obstruction for arbitrary observation and prediction functions. Z3 checks the two rational interval inequalities. | The B108/B118 simulator supplies the common record, funded histories and readings. The conservative bounds z₁ ≤ −0.195 and z₂ ≥ −0.031 come from simulation. The solver takes these bounds as hypotheses. |
| A closed rectangular drive and its reverse have opposite oriented actions despite the same endpoints. | Z3 expands the eight edge contributions and checks the two signs for all positive horizontal and vertical displacements. | The phase-space coordinates, four ordered moves and one-form (X dP − P dX)/2 are specified. The Ramsey phase relation and oscillator energy law enter the physical interpretation separately. |

[B118 x analyzer](../../../experiments/T320/result.md) · [B118 parity and confirmed z values](../../../experiments/T321/result.md) · [B119 signed Ramsey reading](../../../experiments/T323/result.md) · [B119 recovered drive work](../../../experiments/G386/result.md)

## What the proof systems checked

For Rodrigues rotation let the axis be (u,0,w) and replace w by −w under tilt reversal. The first Z3 query asks for a real counterexample to R(u,−w)D = D R(u,w), where D reflects x. Its unsatisfiability is polynomial and even allows arbitrary real values for the supplied sine and cosine. The Lean theorem `ClockRecords.transferAlongWord` then proves by induction that two updates related by such a reflection at a single contact remain related after a whole word. Applying the result to an invariant initial spin gives the measured parity. The numerical slopes and their sampling errors remain experimental outputs. [Reflection derivation](../B108-clock-transfer/symmetry.md)

The second Lean theorem, `ClockRecords.recordObstruction`, quantifies over every deterministic function of the specified record. If two histories have equal records and different exact readings, each such function fails somewhere. The numerical 0.01 statement uses a separate real-arithmetic query. For B119 the two rectangular paths have oriented areas +ab and −ab and return to the same (X,P). With a common position-momentum Hamiltonian this equality fixes their endpoint mechanical energy. An external action-to-phase calibration, choice of phase branch and detector model are required to compare their measured Ramsey signals.

## Replay

The raw Lean frontend log records successful checking of both theorem declarations. The solver log records `unsat` separately for each proposed counterexample. The Lean proof and SMT queries are linked below.

- [Lean source](ClockRecords.lean) · [Compiler output](lean-frontend.log) · [Clean replay](lean-results.txt)
- [SMT queries](check.smt2) · [Z3 C-API runner](check.py) · [Solver results](z3-results.txt)
- [Pinned WebAssembly replay](check_lean_wasm.py) · [File checksums](SHA256SUMS)

On Linux, with Python 3.12 and Z3 shared library 4.13.3, run `python3 check.py`. With a native Lean installation, run `lean ClockRecords.lean`. The recorded run used Lean 4.28.0-pre, compiler commit `38f3c0c45b8df6da2652faff6dcaa15afb5a6981`, through Node 24.22.3 and the published WebAssembly distribution. To reproduce that run, obtain the package using `npm pack --ignore-scripts lean4-wasm@0.0.0` in a temporary directory and run `python3 check_lean_wasm.py /path/to/lean4-wasm-0.0.0.tgz`. The Python runner verifies the npm archive's pinned SHA-512 before extracting it. It requires about one gigabyte of temporary disk space.
