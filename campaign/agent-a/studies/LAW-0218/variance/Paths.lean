import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace Paths
-- Sufficient clearance to choose many integral products m.
theorem clearance (x y e l u : ℝ) (hx : 1 ≤ x) (hy : 1+x ≤ y)
    (he : 1/2 ≤ e) (he' : e ≤ 2)
    (strong : x ≤ 3/2 → 2/3 ≤ e ∧ e ≤ 1)
    (hl : l = max (1/2) (e/2)) (hu : u = min 2 (2*e)) :
    1 + y/25 ≤ y*(u-l-2/100) := by
  by_cases h : x ≤ 3/2
  · obtain ⟨a,b⟩ := strong h
    rw [hl,hu,max_eq_left (by linarith),min_eq_right (by linarith)]
    nlinarith
  · rw [hl,hu]
    have Y : 5/2 ≤ y := by linarith
    have gap : 1/2 ≤ min 2 (2*e) - max (1/2) (e/2) := by
      by_cases j : e ≤ 1
      · rw [max_eq_left (by linarith), min_eq_right (by linarith)]
        linarith
      · rw [max_eq_right (by linarith), min_eq_left (by linarith)]
        linarith
    nlinarith

theorem openBand (e u : ℝ)
    (lo : max (1/2) (e/2) + 1/100 ≤ u)
    (hi : u ≤ min 2 (2*e) - 1/100) :
    51/100 ≤ u ∧ u ≤ 199/100 ∧ 201/400 ≤ e/u ∧ e/u ≤ 199/100 := by
  have a : 1/2 ≤ max (1/2) (e/2) := le_max_left _ _
  have b : e/2 ≤ max (1/2) (e/2) := le_max_right _ _
  have c : min 2 (2*e) ≤ 2 := min_le_left _ _
  have d : min 2 (2*e) ≤ 2*e := min_le_right _ _
  have hu : 0 < u := by linarith
  exact ⟨by linarith, by linarith, (le_div_iff₀ hu).mpr (by linarith),
    (div_le_iff₀ hu).mpr (by linarith)⟩

theorem weightedPower (a : ℝ) (hi : a<3) :
    ∃ d : ℝ, 0 < d ∧ -1 < a+2*(2-a-4*d)-2 := by
  exact ⟨(3-a)/16,by linarith,by linarith⟩

#print axioms clearance
#print axioms openBand
#print axioms weightedPower
end Paths

namespace Paths

theorem disjoint (a b c d j : ℝ) (k : ℝ)
    (u : a^2+b^2=k) (v : c^2+d^2=k) (w : 0 < a*c+b*d)
    (cross : a*d-b*c=j*k) (whole : 1 ≤ j^2) : False := by
  have det : (a^2+b^2)*(c^2+d^2) = (a*c+b*d)^2+(a*d-b*c)^2 := by ring
  rw [u,v,cross,mul_pow] at det
  nlinarith [mul_le_mul_of_nonneg_right whole (sq_nonneg k),sq_pos_of_pos w]

theorem sharpPower (a : ℝ) (ha : a<3) :
    -1 < a+2*(2-a)-2 := by linarith

#print axioms disjoint
#print axioms sharpPower
end Paths
