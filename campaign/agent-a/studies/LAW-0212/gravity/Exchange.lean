import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
namespace Shift

-- b, h are shelf and lost row stresses; B and H are their wave readings.
theorem restore (b h B H t u x y : ℝ)
    (det : b*H-h*B ≠ 0)
    (a : x*(b*H-h*B) = t*H-u*h)
    (c : y*(b*H-h*B) = t*B-u*b) :
    x*b-y*h=t ∧ x*B-y*H=u := by
  constructor
  · apply mul_right_cancel₀ det
    linear_combination b*a - h*c
  · apply mul_right_cancel₀ det
    linear_combination B*a - H*c

theorem meet (f : ℝ → ℝ) (a b : ℝ) (hab : a < b)
    (hc : ContinuousOn f (Set.Icc a b))
    (ha : 0 < f a) (hb : f b < 0) :
    ∃ z ∈ Set.Icc a b, f z = 0 := by
  exact intermediate_value_Icc' hab.le hc ⟨hb.le,ha.le⟩

theorem causal (p q c x y : ℝ) (hp : 0 < p) (hq : 0 < q)
    (h : p^4 = c*x) (g : q^4 = c*y) (e : x = y) :
    p = q := by
  have h1 : p^4 = q^4 := by rw [h,g,e]
  have h2 : p^2 = q^2 := by nlinarith [sq_nonneg (p^2-q^2),sq_nonneg p,sq_nonneg q]
  nlinarith
#print axioms restore
#print axioms meet
#print axioms causal
end Shift
