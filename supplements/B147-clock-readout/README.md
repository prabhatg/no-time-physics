# G457 · What two coincident clock readings can identify

The Lean theorem `ClockReadout.pair_readings_equal` packages equality of both electronic clocks into equality of the ordered record. `ClockReadout.incompatible_exact_decoding` establishes that no deterministic function of this record can reconstruct different spans correctly at both preparations. The input types and decoder are arbitrary. This supplements the G457 Z3 checks of the Hubbard-bond rescaling and the numerical span measurements. The Lean statements take clock equality and unequal spans as hypotheses; they do not formalize the Hamiltonian or the 0.165041 minimax bound.

Run `lean ClockReadout.lean` with Lean 4.14.0. The checked file imports only core Lean and both theorems are axiom-free. This proof was written after scoring; it changes no registered forecast or score.
