import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Content

theorem gravity_sign (ξ : ℝ) : 0 < 4*(1-6*ξ)+45-4*12 ↔ ξ < 1/24 := by
  constructor <;> intro h <;> linarith

theorem gauge_weights (f w : ℝ) (hf : 3*f=4*8) (hw : 3*w= -22+1) :
    3*(f+w)=11 := by linarith

theorem weak_sign (b L : ℝ) (h : 6*b= -44+24+1) (p : 0<L) :
    b*L < 0 := mul_neg_of_neg_of_pos (by linarith) p

theorem root_condition (A Aobs n t : ℝ) (h : 0 < n)
    (eq : Aobs=A-n*t) : Aobs < A ↔ 0<t := by
  constructor
  · intro r
    by_contra! s
    have m := mul_nonpos_of_nonneg_of_nonpos h.le s
    linarith
  · intro r
    have m := mul_pos h r
    linarith

end Content
#print axioms Content.gravity_sign
#print axioms Content.gauge_weights
#print axioms Content.weak_sign
#print axioms Content.root_condition
