# Exact witness and prediction bounds

Interference.lean uses the exact rational A and B contact maps on the gauge-fixed vector (s,a,b), representing physical amplitudes (s,−ia,−ib). For z on the unit circle, the port intensity depends on the real cross coefficient r=±Re(zᵏ). Tracing a perfect path marker deletes that term, giving r=0. The five Lean theorems two_plates_real, clear_port, shifted_port, unread_port and dark_identical evaluate the two-plate cross coefficient, the ABB/AA witness, and the ABA/ABA destructive control. Lean 4.19.0 checked their terms; the axiom report lists only propext.

The QF_LRA queries use the exact rational probabilities and signed readings established by the Lean calculation. Both are unsatisfiable: no single real y can be simultaneously closer than half the respective split to the values at both settings. The proof is for the specified ideal gate formulas. It does not establish a laboratory realization of the phase plates or the physical origin of the contact angles.

```sh
lean Interference.lean
python check.py
```

The verifier uses the Z3 CLI or a dynamically available Z3 C library. [Lean output](lean.log) · [SMT query](phase_blind.smt2) · [Z3 output](z3.log)
