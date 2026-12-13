# Reproduction and scope

[Design commit](https://github.com/prabhatg/no-time-physics/commit/9f04d1fbd4eb011f56479c59903a7b243111408f) · [Frozen file](freeze.sha256) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256)

From the extracted LAW-0123 directory with the pinned tools on PATH run

~~~bash
bash verify.sh
~~~

This checks the archive payload, copies only inputs into a temporary directory, checks the protocol digest, regenerates all outputs, compares standalone Z3 to Python and verifies every payload hash. The manifest omits itself. On other platforms use bash simulate.sh in a disposable copy. BLAS last digits, font rendering and SMT models can differ. All scoring is deterministic. No finite-sample errors are estimated.

| Run | Evidence |
|---|---|
| [flux.py](flux.py) | [36 sector solves](flux.csv), [overlap and reciprocal checks](overlap.csv), [packet integration](packet.csv). Maximum stationary check residual 2.00×10⁻¹⁴. Maximum 64 to 128 node change 1.93×10⁻¹⁴. These compare quadrature orders, not rigorous continuum error bars. |
| [exact.py](exact.py) | [Exact arithmetic](exact.log) at both clean sizes, both sectors and E=3/5, plus the earlier ideal leakage coefficient. Independent bit-mask graph construction. |
| [circuit.py](circuit.py) | [40 lifted residual checks](circuit.log). Reuses the scalar solver, checks all tag words and both d signs in 2,048 internal dimensions per vertex. Constructs the full stationary vector and applies actual gate blocks to it. The probe charge is represented by port identity, the memory charge by the sector. No explicit oscillator bath. |
| [records.py](records.py) | [Signs, errors and energy](records.csv) and [Markov challenge](markov.csv). The ladder amplitudes interfere before squaring. D and mutualBits refer to the source, idealRecordBits to the ideal outgoing classical symbols per incident launch. Fields and impulses refer to true A positive on completion. Tiny negative zeros and out-of-range residuals at machine precision are retained. |
| [switch.py](switch.py) | [27 intervention tests](switch.csv) and [figure](selection.png). The equal-weight pool is valid here because d is fair and completion rates coincide. |
| [search.py](search.py) | [SMT-LIB](queries.smt2), [named results](solver.log), [standalone](standalone.log), [witnesses](witnesses.csv). Weight order is lexicographic on tags then d, + before −. Each rational witness is scored for three shifts. |

## Formal limits and run history

[Memory.lean](Memory.lean) checks 12 statements on arbitrary length post-write paths, reversible transport, erasure, cuts given interior continuity, and scaled physical accounts. [Selection.lean](Selection.lean) checks 11 statements including a sum bound for arbitrary finite lists of disk points, a variance implication given moment bounds, and a cleared-denominator sector identity. Integer statements apply to scaled rational quantities when the displayed hypotheses hold. [Memory axioms](Memory.log) and [selection axioms](Selection.log) contain no placeholders or user axioms. Lean does not prove the Schrödinger scattering construction, operator trace norm result, continuity from the Hamiltonian, full matrix implementation, or field equations.

Z3 gives 31 unsatisfiable negations and six satisfiable probability laws. The first 14 queries work on 32 real weights, the rest on stated scalar assumptions. Exact sector transmissions come from SymPy. The clean numerical enclosure in Z3 assumes the checked η interval. The shifted scalar inequality assumes η≥0.95, verified numerically for the left shift. Neither solver certifies the apparatus as a law of nature. No final unknowns or timeouts. A development Lean inference failure required typing the nonnegative scale explicitly. A first standalone export rejected real power syntax, leaving two queries incomplete. Replacing the squares by products made both complete solver runs agree. No forecast was edited.

The LAW-0122 archive passed its original manifest, but the first regenerated solver.log and witnesses.csv differed under Z3 4.15.4. Replaying with its specified 5.5.0 reproduced **all 42 files**. This parent replay is separate from the new study.
