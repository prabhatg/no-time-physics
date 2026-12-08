# Ballistic count and translation checks

For a packet with weights 5−|j| on j=−4,…,4, the squares on even offsets sum to 45 and those on odd offsets to 40. Both centers are even. During the 19 ballistic layers two initially opposite rays coincide once exactly when their starting sites have the same parity. At the enabled contact the swap branch carries probability (4/5)². Its final rail pair LR distinguishes it from the unswapped RL branch, and the mapping of initial coordinates to either branch's outgoing coordinates is injective. The Lean theorems evaluate the exact encounter probability, reversed-partner probability and positive rail covariance from these premises.

The SMT queries use integer coordinates modulo 96. They check that joint translation by one leaves the mobile coincidence predicate invariant and can change the pinned predicate. Independent rails and the two-body shift themselves commute with joint translations. Commutation of the whole mobile update and conservation of all total-quasimomentum weights follow analytically. The SMT query alone does not implement the unitary or certify the floating-point spectra.

```sh
lean Ballistic.lean
python check.py
```

Tested with Lean 4.19.0 and Z3 4.13.3.0. [Lean output](lean.log) · [SMT](translation.smt2) · [Z3 output](z3.log)
