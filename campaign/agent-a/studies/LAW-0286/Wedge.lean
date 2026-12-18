import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Wedge
-- Bivector in the ordered coordinates (12,23,31 ; 34,14,24)
def B := ℝ × ℝ × ℝ
noncomputable def dot (x y : B) := x.1*y.1 + x.2.1*y.2.1 + x.2.2*y.2.2
theorem sym (x y : B) : dot x y = dot y x := by unfold dot; ring
theorem definite (x : B) (h : dot x x =0) :
    x.1=0 ∧ x.2.1=0 ∧ x.2.2=0 := by
  unfold dot at h
  have h₁ := sq_nonneg x.1
  have h₂ := sq_nonneg x.2.1
  have h₃ := sq_nonneg x.2.2
  refine ⟨?_,?_,?_⟩ <;> nlinarith

theorem anti (x y a b : B) : dot x b-dot y a = -(dot a y-dot b x) := by
  rw [sym x b, sym y a]; ring
theorem vanish (x y : B) : dot x y-dot y x=0 := by rw [sym x y];ring
theorem signed (a b : ℝ) : 2*a*b=((a+b)^2-(a-b)^2)/2 := by ring
theorem inverse (a b : ℝ) : (a+b+a-b)/2=a ∧ (a+b-(a-b))/2=b := by
  constructor <;> ring
theorem opposite (a b : ℝ) : (a=b → a= -b → a=0 ∧ b=0) := by
  intro h k
  constructor <;> linarith
theorem scalarBlock (s a b : ℝ) (h : s^2=1) :
    2*s*a*b=((a+s*b)^2-(a-s*b)^2)/2 ∧ s*(s*b)=b := by
  constructor
  · ring
  · rw [← mul_assoc, ← sq,h,one_mul]
theorem chiralSwap (a b : ℝ) : (a+(-b))^2=(a-b)^2 := by ring
theorem gram (m : ℝ) : m^4 * (12*m^2) - (4*m^3)^2 = -4*m^6 := by ring
theorem gramNegative (m : ℝ) (h : m≠0) : -4*m^6<0 := by
  have t := pow_pos (abs_pos.mpr h) 6
  rw [show |m|^6=m^6 by exact Even.pow_abs (by decide : Even 6) m] at t
  linarith
theorem star (q : ℝ) (h : q*q=1/2) : (48*q*q)*16/(2*120^2)=1/75 := by
  linarith
theorem axial (q : ℝ) (h : q*q=1/2) : 12*q*q=6 := by linarith
theorem blockCount : (3+3=6) ∧ (4+4=8) ∧ (6+6=12) := by decide
theorem transfer (a b x y : ℝ) : (a*x+b*y)^2 ≥ 0 := sq_nonneg _
theorem slope (u v : ℝ) : ((4*u+v)-(8*u+v))^2=16*u^2 := by ring
#print axioms sym
#print axioms definite
#print axioms anti
#print axioms vanish
#print axioms signed
#print axioms inverse
#print axioms opposite
#print axioms scalarBlock
#print axioms chiralSwap
#print axioms gram
#print axioms gramNegative
#print axioms star
#print axioms axial
#print axioms blockCount
#print axioms transfer
#print axioms slope
end Wedge
