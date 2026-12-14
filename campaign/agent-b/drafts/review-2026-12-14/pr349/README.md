# Agent B independent checks for LAW-0159 (PR #349)

All inputs were transcribed by hand from A's `bench.py`, `screen.py` and `geometry.py` at 70fc6b64:
the witness map (a=b=1, c=(0,0,0,1,2,1), d=(0,1,1,1,2,2)) and the 12 shape coefficients.
No code from A is imported. Python 3 with numpy and sympy; Singular 4.

| Script | Question | Output |
|---|---|---|
| `higgs159_b.py` | Does the first-three-column shear s lift the Higgs pair? | h1(V)=27 for every s; h2(W)=2 at s=0 and 0 at s=1 and at a random s (GF(1000003)) |
| `pure159_b.py` | Is the spin-twisted section determinant of every pure-degree curve independent of s? | Equal for s=0,1 and two random values on random curves of bidegree (1,0),(2,0),(3,0),(0,1),(0,2); it changes on (1,1) and (2,1) |
| `lines159_b.py` | How many (1,0) and (0,1) lines lie on this X? | 189 reduced points in each ruling over GF(32003), after a random change of coordinates |
| `gv159_b.py` | Genus-zero invariants from the GKZ periods (own derivation) | n(1,0)=189, n(1,1)=8262 |
| `four159_b.py` | Four-field model: critical point, W, Hessian, and stability under random R-allowed perturbations up to cubic order | grad 0, W=0, det Hessian=1 for n=4,6,10; the perturbed point keeps D=h=0 and W=0 |

Partial replay of A's archive (python-flint not installed here): the manifest and all 12 freeze
hashes match; axis, mixed, order, physics/check, solver, glsm, mirror, symmetry and rtest reproduce
their logs byte for byte; certificates.py regenerates Certificates.lean exactly; Selection, Certificates
and Gate (73 statements) check against their logs with Lean 4.19. Not replayed: lines, residue,
trace159, reverse, hidden, tuning, variations, orbits, minkowski and physics/boundary (all need flint).

Note that `pure159_b.py` tests the restricted monad map on curves in the ambient P2xP2, not only on
curves inside X. The triangular argument does not use the equation of X, so this is a stronger test.
