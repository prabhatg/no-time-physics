import Std

-- Unit: any additive energy group with integer ledger entries after rescaling.
theorem exchange_resonance (m c : Int) :
    (2*m+c = 4*c) ↔ 2*m = 3*c := by omega

theorem shared_gap (m a b : Int) (ha : 2*m+a = 4*a)
    (hb : 2*m+b = 4*b) : a = b := by omega

theorem vacuum_cost (h e after : Int) (he : 0 < e)
    (hbalance : h = after + e) : after < h := by omega

theorem overlap_defect (c : Int) (hc : 0 < c) :
    6*c ≠ 8*c ∧ 10*c ≠ 8*c := by omega

-- Conditional transpositions on type labels in a fixed address sector.
def flipAt {ι : Type} [DecidableEq ι] (a : ι) (ok : Bool)
    (s : ι → Bool) : ι → Bool :=
  fun j => if j = a ∧ ok = true then !(s j) else s j

theorem flip_involutive {ι : Type} [DecidableEq ι] (a : ι) (ok : Bool)
    (s : ι → Bool) : flipAt a ok (flipAt a ok s) = s := by
  funext j
  by_cases h : j = a ∧ ok = true <;> simp [flipAt,h]

theorem flips_commute {ι : Type} [DecidableEq ι] (a b : ι) (ok next : Bool)
    (s : ι → Bool) :
    flipAt a ok (flipAt b next s) = flipAt b next (flipAt a ok s) := by
  funext j
  unfold flipAt
  split <;> split <;> simp_all

-- Error radii scaled by a common denominator. The gap is 3/4.
theorem separate_records (r r' d : Int) (budget : 4*(r+r') < 3*d)
    (x : Int) (low : 4*x ≤ d + 4*r) (high : 4*d ≤ 4*x + 4*r') :
    False := by omega
