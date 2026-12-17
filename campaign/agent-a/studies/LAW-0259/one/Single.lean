import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Single

theorem radius (l q b : ℝ) (h : l+q+b=1) :
    l+2*q+4*b=4-3*l-2*q := by linarith

theorem pole (l q b : ℝ) (h : l+q+b=1) :
    2*(l+2*q+4*b)^2=32-4*(3*l+2*q)*4+2*(3*l+2*q)^2 := by
  rw [radius l q b h]
  ring

theorem light (b c z : ℝ) (hc : 0≤c) (hz : z^2≤3) :
    b+c*z^2≤b+3*c := by nlinarith

theorem heavy (b c z : ℝ) (hb : 0≤b) (hz : 3≤z^2) :
    3*(b+c*z^2)≤(b+3*c)*z^2 := by nlinarith

theorem winding (x y a : ℝ) : (a*x)^2+(a*y)^2=a^2*(x^2+y^2) := by ring

theorem aligned (x y u v : ℝ) (hx : x^2+y^2=1) (hu : u^2+v^2=1)
    (h : x+u=2) : x=1 ∧ y=0 ∧ u=1 ∧ v=0 := by
  have a : x=1 := by nlinarith [sq_nonneg (x-1),sq_nonneg (u-1)]
  have b : u=1 := by linarith
  exact ⟨a,by nlinarith,b,by nlinarith⟩

theorem cubicTrace (x y u w : ℝ) :
    ((x+u)*((x+u)^2+y^2)+(x-u)*((x-u)^2+y^2)+
     x*(x^2+(y+w)^2)+x*(x^2+(y-w)^2))/4 =
    x*(x^2+y^2)+x*(3*u^2+w^2)/2 := by ring

theorem source (z e t : ℝ) :
    2*e*(1+t^2*z^2*(1+e*z^2)^2)-
      (1+e*z^2)*t^2*((1+e*z^2)^2+2*z^2*e*(1+e*z^2))=
      2*e-t^2*(1+e*z^2)^3 := by ring


#print axioms radius
#print axioms pole
#print axioms light
#print axioms heavy
#print axioms winding
#print axioms aligned
#print axioms cubicTrace
#print axioms source
end Single
