import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Recorder
-- H,A,D,W are sin² of the half phase per layer.
theorem cubic (H G p : ℝ) :
    H + (H+2*G*p) = 2*(H+G*p) ∧
    H+4*G*p*(1-p)-H = 4*((H+G*p)-H)*(1-p) := by
  constructor <;> ring

theorem inverse (H A W p q G F : ℝ) (gap : H < A)
    (ha : A=H+G*p) (hb : A=H+F*q)
    (hw : W-H=4*(A-H)*(1-p)) (ht : W-H=4*(A-H)*(1-q)) :
    p=q ∧ G=F := by
  have pos : 4*(A-H) ≠ 0 := by linarith
  have h := mul_left_cancel₀ pos (hw.symm.trans ht)
  have hp : p=q := by linarith
  subst q
  have hn : p ≠ 0 := by
    intro e
    rw [e,mul_zero] at ha
    linarith
  have hgf : G*p=F*p := by linarith
  exact ⟨rfl,mul_right_cancel₀ hn hgf⟩

theorem ratio (H A D : ℝ) (h : H<A) :
    (D-A)/(A-H) < 1 ↔ D+H-2*A<0 := by
  rw [div_lt_iff₀ (sub_pos.mpr h)]
  constructor <;> intro eq <;> linarith

theorem rescale (m b a r : ℝ) (h : r ≠ 0) :
    (m/r)*(r*b)=m*b ∧ r*b/(r*a)=b/a := by
  exact ⟨by rw [← mul_assoc,div_mul_cancel₀ m h],mul_div_mul_left b a h⟩

end Recorder
#print axioms Recorder.cubic
#print axioms Recorder.inverse
#print axioms Recorder.ratio
#print axioms Recorder.rescale
