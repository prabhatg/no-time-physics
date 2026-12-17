import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Lock

theorem local_fields (x y c : ℝ) : (x-y)^2 + 4*c^2 = (x+y)^2 - 4*(x*y-c^2) := by ring
theorem aligned (x y : ℝ) : (x-y)+(y-x) = 0 ∧ (x+y)^2 = (x-y)^2 + 4*x*y := by
  constructor <;> ring

theorem electric (a b t : ℝ) (h : a^2 = t^2) (g : b=0) :
    (a^2+b^2)=t^2 := by rw [h,g];ring

theorem passive (x y k h : ℝ) : x*(k*y-h*x)+y*(-k*x) = -h*x^2 := by ring

theorem integrated (U W Z k D : ℝ) (h : 0 ≤ W)
    (a : U^2 ≤ W*Z) (b : Z ≤ k*D) : U^2 ≤ W*k*D := by
  nlinarith [mul_le_mul_of_nonneg_left b h]

theorem field_bound (b b0 u c : ℝ) (h : b0 ≤ b+u)
    (_hb : 0 ≤ u) (hc : 0 ≤ c) (e : u^2 ≤ c^2) : b0 ≤ b+c := by
  nlinarith

theorem enough (w f d : ℝ) (x : f ≤ w)
    (hw : 0 ≤ w) (hf : 0 ≤ f) (hd : w^2 ≤ d) : f^2 ≤ d := by nlinarith

theorem budget (E W P D u : ℝ) (h : E + W ≤ P + D) (p : P ≤ u)
    (e : D ≤ E) : W ≤ u := by linarith

theorem rotation (b e co si : ℝ) (h : co^2+si^2=1) :
    (b*co-e*si)^2+(e*co+b*si)^2 = b^2+e^2 := by
  linear_combination (b^2+e^2)*h

theorem delayed (b e t : ℝ) (h : b=e) : b*t-e*t=0 := by rw [h];ring

theorem passive_window (E B D k t : ℝ)
    (h : E+B ≤ D) (g : B ≥ k*D) (j : k ≥ t) (d : 0 ≤ D) :
    E ≤ (1-t)*D := by nlinarith

end Lock
#print axioms Lock.local_fields
#print axioms Lock.aligned
#print axioms Lock.electric
#print axioms Lock.passive
#print axioms Lock.integrated
#print axioms Lock.field_bound
#print axioms Lock.enough
#print axioms Lock.budget
#print axioms Lock.rotation
#print axioms Lock.delayed
#print axioms Lock.passive_window

namespace Lock
theorem latch (E B R : ℝ) (g : E+B ≤ R) (h : 89*R ≤ 100*(E-B)) :
    200*B ≤ 11*R := by linarith

theorem excess (x y : ℝ) : ((x-y)^2-(x+y)^2)/2 = -2*x*y := by ring

theorem two_conductors (e₁ e₂ d₁ d₂ l : ℝ)
    (a : l ≤ d₁) (b : l ≤ d₂) :
    l*(e₁^2+e₂^2) ≤ d₁*e₁^2+d₂*e₂^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (sq_nonneg e₁),
    mul_nonneg (sub_nonneg.mpr b) (sq_nonneg e₂)]
end Lock
#print axioms Lock.latch
#print axioms Lock.excess
#print axioms Lock.two_conductors
