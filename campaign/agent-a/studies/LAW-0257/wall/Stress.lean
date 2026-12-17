import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
namespace Stress

-- q = spatial derivative along x. r,s are transverse derivatives.
-- h,j = mixed transverse second derivatives; qz=px.
theorem balance (p q r s px pt xx yy zz h j U : ℝ)
    (field : pt=xx+yy+zz-U/32) :
    (-32*(pt*q+p*px)) +
    (32*(p*px+q*xx-r*h-s*j)-U*q) +
    32*(h*r+q*yy+j*s+q*zz)=0 := by
  linear_combination -32*q*field

theorem slab (L R d : ℝ) (a : L= -d) (b : R=0) : L-R= -d := by linarith

theorem areaContrast (k x y z u : ℝ) :
    let r:=k-x-y-z-u
    r+2*x-((r+2*y)+(r+2*z))/2=2*x-y-z := by dsimp; ring

theorem axisWall (d : ℝ) :
    3*(0-d-d/3)= -2*(0+d+d) := by ring

theorem square (f g : ℝ) :
    16*g^2+f^2=(4*g-f)^2+8*g*f := by ring

theorem merge (x y z E F : ℝ) (a : 8*(y-x)≤E) (b : 8*(z-y)≤F) :
    8*(z-x) ≤ E+F := by linarith

theorem rowBound (E a b : ℝ)
    (h : E ≥ 60*(1-b^4)^2 ∨ E ≥ 16*(b-b^5/5))
    (k : a ≤ 60*(1-b^4)^2) (l : a ≤ 16*(b-b^5/5)) : E≥a := by
  rcases h with i|i <;> linarith

theorem twistCap (E : ℝ)
    (h : E ≥ 60*(1-(21/25:ℝ)^4)^2 ∨ E ≥ 16*((21/25:ℝ)-(21/25:ℝ)^5/5)) :
    E ≥ 12 := by rcases h with i|i <;> linarith

theorem factor (y d : ℝ) :
    y^3*(1-y^4)/4-7*d*y^6*(y-1)/64 =
    y^3*(1-y)*(1+y+y^2+(1+7*d/16)*y^3)/4 := by ring

theorem monotone (s d : ℝ) (h : d≥0) :
    -1+2*s-3*(1+7*d/16)*s^2 < 0 := by
  nlinarith [sq_nonneg (s-1),sq_nonneg s,mul_nonneg h (sq_nonneg s)]

theorem endpoints (d : ℝ) :
    (1-(-1:ℝ)^4)^2+d*(1-8*(-1:ℝ)^7+7*(-1:ℝ)^8)/16=d := by ring

theorem twistDefect (y d : ℝ) :
    d*(1-8*(-y)^7+7*(-y)^8)/16-d*(1-8*y^7+7*y^8)/16=d*y^7 := by ring

theorem bulkStress (k x y z u : ℝ) :
    (k-x-y-z-u+2*x)+(k-x-y-z-u+2*y)+(k-x-y-z-u+2*z)=
    3*(k-u-(x+y+z)/3) := by ring
#print axioms balance
#print axioms slab
#print axioms areaContrast
#print axioms axisWall
#print axioms square
#print axioms merge
#print axioms rowBound
#print axioms twistCap
#print axioms factor
#print axioms monotone
#print axioms endpoints
#print axioms twistDefect
#print axioms bulkStress
end Stress
