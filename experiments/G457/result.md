# G457 · Identical charge and spin frequencies with different ruler spans

The 8 issued configurations produced 6 recorded expectations, 1 missed return and 1 exhausted record. The candidate exceeded 0.01 marked length units on 0 recorded configurations and the rival on 3. Their largest absolute deviations were 1.687539e-14 and 0.22005475. The alternative numerical construction changed the benchmark by at most 1.16e-11.

Changing α→mα and k→m²k keeps αx and both electronic frequencies fixed at zero external force while changing x→x/m. The independent mechanical standard resolves this ambiguity.

The scope and included physical scales are in [the frozen protocol](protocol.md). [Every forecast and signed residual](readings.csv) · [Numerical scores](scores.json) · [Signed-error figure](figure.svg).

## Exact scale check after scoring

For m>0 set α′=mα, k′=m²k and x′=x/m at zero applied force. Then t₀−α′x′=t₀−αx. At equal U this preserves the entire electronic Hamiltonian and both clock frequencies. The new spring plus electronic force equals m times the original force, so the scaled deformation also balances. On this registered family the curvature is bounded below by k−8α²/U>0; the stationary point is unique. The endpoint span is L₀+x/m. The two identities have separately checked real-arithmetic counterexample queries in [scale.smt2](scale.smt2); both returned unsatisfiable using [the Z3 C-API runner](check_scale.py). The identities concern this prescribed Hamiltonian and static clamp model. They do not certify a laboratory apparatus.
