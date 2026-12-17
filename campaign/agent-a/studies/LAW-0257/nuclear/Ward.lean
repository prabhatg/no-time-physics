import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace Ward

theorem contraction (e x y z m : ℝ) (h : e^2-x^2-y^2-z^2=m^2) :
    2*e^2-2*x^2-2*y^2-2*z^2=2*m^2 := by linarith

theorem full (m b : ℝ) (p : m ≠ 0) : b*(2*m^2)/(2*m)=b*m := by
  field_simp; ring
theorem defect (z n h w d b : ℝ) :
 z*(b*h)+n*(b*w)-b*d=b*(z*h+n*w-d) := by ring
theorem rival (f d b k : ℝ) :
 b*f-(1-k)*b*d-b*(f-d)=k*b*d := by ring
theorem common (u v b : ℝ) : (b*u)*v=(b*v)*u := by ring
theorem split (a b d e k : ℝ) :
 (a+k*d)*b-(b+k*e)*a=k*(d*b-e*a) := by ring
theorem scale (c f g : ℝ) (p : c ≠ 0) : (c*f)/(c*g)=f/g := by
  exact mul_div_mul_left f g p
theorem gap (s a t r : ℝ) :
  s*(a*r)*t=s*a*(t*r) := by ring
theorem mirror (s t a u v : ℝ) (h : u*v=1) :
  (s*a*u)*(t*a*v)=s*t*a^2 := by
  calc
   _ = s*t*a^2*(u*v) := by ring
   _ = _ := by rw [h,mul_one]
theorem unique (a b : ℝ) (pa : 0<a) (pb : 0<b) (h : a^2=b^2) : a=b := by
  nlinarith
theorem ratio (a b u v x y : ℝ) (h : u*v=1) (i : x*y=1) :
 (a*u)*(a*v)-(b*x)*(b*y)=(a-b)*(a+b) := by
 calc
  _ = a^2*(u*v)-b^2*(x*y) := by ring
  _ = _ := by rw [h,i];ring

#print axioms contraction
#print axioms full
#print axioms defect
#print axioms rival
#print axioms common
#print axioms split
#print axioms scale
#print axioms gap
#print axioms mirror
#print axioms unique
#print axioms ratio
end Ward
