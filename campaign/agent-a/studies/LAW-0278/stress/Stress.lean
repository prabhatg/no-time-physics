import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace StepStress
-- Time and spatial edges scaled to unit labels.
theorem displacement (p f h D M : ℝ) (he : h-2*f+p=D-M*f) :
    ((h-f)^2+M*h*f)-((f-p)^2+M*p*f)=D*(h-p) := by
  linear_combination (h-p)*he
theorem link (dn d dn' z zp : ℝ) (h : dn'=dn-d) :
    dn'*z + dn*(zp-z)=dn*zp-d*z := by
  rw [h];ring
theorem positive (x h f : ℝ) (hx : 0 < x) (hl : x < 4) (hn : f ≠ 0) :
    0 < (h-f)^2+x*h*f := by
  have a : 0 < x*(4-x)*f^2 := mul_pos (mul_pos hx (by linarith)) (sq_pos_of_ne_zero hn)
  nlinarith [sq_nonneg (2*h+(x-2)*f)]
theorem lapseFail (x : ℝ) (hx : 0 < x) :
    0 < ((1-x)-1)^2+x-((1-1)^2+x) := by
  nlinarith [sq_pos_of_pos hx]
theorem conservedSlope (x c R : ℝ) (hc : c=1-x/2) (hr : R=1-c^2) :
    x*(1+c)=2*R := by rw [hr,hc]; ring
theorem separate (s b w : ℝ) (hw : 0 < w) (hb : 0 < b) (hs : 0 < s)
    (h : w^2=s*(1-b^2*s/4)) : w < s/w := by
  rw [lt_div_iff₀ hw]
  nlinarith [mul_pos (sq_pos_of_pos hb) (sq_pos_of_pos hs)]
end StepStress
#print axioms StepStress.displacement
#print axioms StepStress.link
#print axioms StepStress.positive
#print axioms StepStress.lapseFail
#print axioms StepStress.conservedSlope
#print axioms StepStress.separate
