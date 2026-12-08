import Std.Tactic

def censored : Nat → Nat
  | 0 => 1
  | n+1 => 2^(n+1) + censored n

-- The expectation of min(N,13) for hazard 1/2, in units of 1/4096 passes.
theorem cappedMean : censored 12 = 8191 ∧ 12*censored 12 = 98292 := by decide
