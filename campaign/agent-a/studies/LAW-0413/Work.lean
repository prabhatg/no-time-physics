import Mathlib

namespace L413
open MeasureTheory

def amp (w a x : ℝ) := Real.exp (-w*(x-a)^2)

theorem kernel (w a b x : ℝ) :
    amp w a x * amp w b x =
    Real.exp (-(w/2)*(a-b)^2) * (amp w ((a+b)/2) x)^2 := by
  unfold amp
  rw [pow_two (Real.exp _), ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
  congr 1
  ring

-- This normalized one-axis integral tensorizes over five independent axes.
theorem overlap (w a b : ℝ) :
    (∫ x : ℝ, amp w a x * amp w b x) =
    Real.exp (-(w/2)*(a-b)^2) * (∫ x : ℝ, (amp w 0 x)^2) := by
  simp_rw [kernel]
  rw [integral_const_mul]
  have h := integral_add_right_eq_self (fun x : ℝ => (amp w 0 x)^2) (-((a+b)/2)) (μ := volume)
  simp only [amp, sub_zero, ← sub_eq_add_neg] at h ⊢
  rw [h]

theorem placement (n : ℕ) (h : n ≤ 3) :
    (2*n + 3*(3-n) = 8 ↔ n = 1) := by omega

theorem count : (3+1 : ℕ) < 13 ∧ (3+1+3 : ℕ) < 13 := by decide

theorem odd (a b c d : ℂ) :
    (a*1 + b*(-1) + c*0, b*1+a*(-1)+c*0, c*1+c*(-1)+d*0) =
    (a-b,-(a-b),0) := by simp [sub_eq_add_neg, add_comm]

theorem width (t : ℝ) (h : 0 ≤ t) :
    4*(1-t^9) ≤ 9*(1-t^4) := by
  have id : 9*(1-t^4)-4*(1-t^9) =
      (1-t)^2*(5+10*t+15*t^2+20*t^3+16*t^4+12*t^5+8*t^6+4*t^7) := by ring
  apply sub_nonneg.mp
  rw [id]
  positivity

theorem hierarchy (a b : ℝ) (h : 4*(1-b) ≤ 9*(1-a)) :
    1+a/3-4*b/3 ≤ (8/3)*(1-a) := by linarith

theorem propagate (z w x y : ℂ) (h : x = y) : z*x + w*0 - z*y = 0 := by rw [h]; ring

#print axioms kernel
#print axioms overlap
#print axioms placement
#print axioms count
#print axioms odd
#print axioms width
#print axioms hierarchy
#print axioms propagate
end L413
