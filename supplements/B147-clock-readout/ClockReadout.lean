namespace ClockReadout

/-- Equal clock records and unequal spans make exact reconstruction from these
    records alone impossible. The types and the deterministic decoder are arbitrary. -/
theorem incompatible_exact_decoding
    {S O L : Type}
    (clock : S → O) (span : S → L) (read : O → L)
    (a b : S) (equalClock : clock a = clock b) (unequalSpan : span a ≠ span b) :
    ¬ (read (clock a) = span a ∧ read (clock b) = span b) := by
  intro both
  apply unequalSpan
  exact both.1.symm.trans ((congrArg read equalClock).trans both.2)

/-- Two independent clock observations together still identify the same ordered
    pair if each component reading coincides. -/
theorem pair_readings_equal {S A B : Type} (charge : S → A) (spin : S → B)
    (a b : S) (hc : charge a = charge b) (hs : spin a = spin b) :
    (charge a, spin a) = (charge b, spin b) := by
  rw [hc, hs]

#print axioms incompatible_exact_decoding
#print axioms pair_readings_equal
end ClockReadout
