import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace FreeEcho

theorem three (a b h u : ℝ) :
    (a - b*h + u*h^2/2) - 2*a + (a + b*h + u*h^2/2) = u*h^2 := by ring

theorem shortLimit (n curvature diff : ℝ)
   (hc : 15*n = -8*curvature) (hd : diff = 4*curvature) :
   diff = -(15/2:ℝ)*n := by linarith

theorem clock (a b g : ℝ) : (g*a)*b=(g*b)*a := by ring

theorem correction (a b c d : ℝ) (he : a+4*b=c+4*d) (hg : b=d) :
    a=c := by linarith

#print axioms three
#print axioms shortLimit
#print axioms clock
#print axioms correction
end FreeEcho
