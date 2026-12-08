import Std.Tactic

namespace PassiveHerald

/-- Equal launch counts in two preparations. If observed successes differ by more
    than twice the error budget, a single predicted success count cannot fit both. -/
theorem counts_incompatible (lo hi pred err : Nat)
    (span : lo + err + err < hi)
    (fitsLo : pred ≤ lo + err)
    (fitsHi : hi ≤ pred + err) : False := by
  omega

end PassiveHerald
