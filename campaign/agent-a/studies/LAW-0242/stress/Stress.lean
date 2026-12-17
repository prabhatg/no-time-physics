import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Stress

-- Fourier conservation in energy/momentum channels.
theorem trace (w p t y z : ℝ) (he : w*t=p*y) (hm : w*y=p*z) :
    w^2 * (z-t)=(w^2-p^2)*z := by
  linarith [congrArg (fun a : ℝ => a*w) he, congrArg (fun a : ℝ => a*p) hm]

theorem timelike (w p k m : ℝ) (hm : 0<m) (hp : p^2≤k^2)
    (h : w^2=m^2+k^2) : 0<w^2-p^2 := by
  nlinarith [mul_pos hm hm]

theorem lineLimit (h x : ℝ) : h^2+2*h*x+x^2=(h+x)^2 := by ring

theorem threshold (w m k recoil : ℝ) (hm : 0<m)
    (hw : 0<w) (hr : 0 ≤ recoil) (h : m=w+recoil)
    (hs : w^2=m^2+k^2) : k=0 := by
  nlinarith [mul_nonneg hw.le hr]

theorem matched (a b : ℝ) (ha : a=3/20) (hb : b<224/1000) :
    1+17*a/225-37*b/1225 > 1.0045 := by linarith

#print axioms trace
#print axioms timelike
#print axioms lineLimit
#print axioms threshold
#print axioms matched
end Stress
