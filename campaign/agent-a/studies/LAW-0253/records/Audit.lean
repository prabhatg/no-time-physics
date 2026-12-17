import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Audit
theorem auditClick (p a : ℝ) (h : a ≥ 915/1000) (k : a-p ≤ 5/1000) :
    91/100 ≤ p := by linarith

theorem auditWrong (w a : ℝ) (h : a ≤ 65/1000) (k : w-a ≤ 5/1000) :
    w ≤ 7/100 := by linarith

theorem pooled (p w : ℝ) (h : 91/100 ≤ p) (k : w ≤ 7/100) :
    13*w ≤ p := by linarith

theorem mixture (a b c d : ℝ) (h : 13*a ≤ c) (g : 13*b ≤ d) :
    13*(a+b) ≤ c+d := by linarith

theorem boundStep (x y z w n : ℝ) (a : x ≤ n*z) (b : y ≤ n*w) :
    x+y ≤ n*(z+w) := by linarith

theorem message (x b r : ℝ) (a : x ≤ r) (h : 0 ≤ b) : b*x ≤ b*r :=
  mul_le_mul_of_nonneg_left a h

theorem exponent (c h : ℝ) (p : c ≥ 91/100) (b : h ≤ 2/5) :
    87/10 ≤ 16*c*(1-h) := by
  nlinarith

theorem slot (s i a b u v d : ℝ) :
    ((a+s*i+u+d)-(b+s*v+u))-(a-b+s*(i-v))=d := by ring

theorem center (d w t m : ℝ) (h : t=16*w) :
    d+w+m-(t+16*m)/16=d := by linarith

theorem slope (a b : ℝ) :
    ((a+3*b)-(a+b))/2=b ∧ (a+3*b)+(a+b)=2*(a+2*b) := by
  constructor <;> ring

theorem gauge (a v s l b : ℝ) :
    a+s*l+v=a+s*(l+b)+(v-s*b) := by ring

theorem aliasing (s a l q : ℝ) :
    a+s*l=(a+s*(l-q))+s*q := by ring
#print axioms auditClick
#print axioms auditWrong
#print axioms pooled
#print axioms mixture
#print axioms boundStep
#print axioms message
#print axioms exponent
#print axioms slot
#print axioms center
#print axioms slope
#print axioms gauge
#print axioms aliasing
end Audit
