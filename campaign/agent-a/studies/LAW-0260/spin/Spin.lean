import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Spin

theorem twins (g a b x r : ℝ) :
    -g*(a+r*x)+(b+g*r)*x = -g*a+b*x := by ring

theorem full (p n p' n' : ℝ) (h : p+n=p'+n') (j : p-n=p'-n') :
    p=p' ∧ n=n' := by constructor <;> linarith

theorem split (m a b d : ℝ) (h : 0<m) (j : 0<d)
    (k : 2*m^2*d^2*a=2*m^2*d^2*b) : a=b := by
  exact mul_left_cancel₀ (by positivity : 2*m^2*d^2 ≠ 0) k

theorem fixed (d g x a r : ℝ) (h : 0<g) (j : -g*a+d*x = -g*r+d*x) :
    a=r := by
  apply mul_left_cancel₀ h.ne'
  linarith

theorem sufficient (a b c d x y g : ℝ) (h : 0<g) (k : x<y)
    (u : -g*a+b*x= -g*c+d*x) (v : -g*a+b*y= -g*c+d*y) :
    a=c ∧ b=d := by
  have s : b=d := by
    apply mul_left_cancel₀ (sub_pos.mpr k).ne'
    linarith
  rw [s] at u
  exact ⟨fixed d g x a c h u,s⟩

theorem channels (s t u m a b : ℝ) (h : s+t+u=3*m) :
    (a*(s-m)-b*(s-2*m))+(a*(t-m)-b*(t-2*m))+
    (a*(u-m)-b*(u-2*m))=3*b*m := by
  calc
    _ = (a-b)*(s+t+u-3*m)+3*b*m := by ring
    _ = _ := by rw [h]; ring

theorem projection (x y z a b m : ℝ) (h : x+y+z=0) :
    (a*x+b*m)^2+(a*y+b*m)^2+(a*z+b*m)^2 =
    a^2*(x^2+y^2+z^2)+3*b^2*m^2 := by
  calc
    _ = a^2*(x^2+y^2+z^2)+3*b^2*m^2+2*a*b*m*(x+y+z) := by ring
    _ = _ := by rw [h]; ring

theorem floor (a x y z b m : ℝ) :
    3*b^2*m^2 ≤ a^2*(x^2+y^2+z^2)+3*b^2*m^2 :=
    le_add_of_nonneg_left (by positivity)

theorem shape (s m y : ℝ) :
    (s-m)^2 + ((m-s)*(1+y)/2)^2 + ((m-s)*(1-y)/2)^2 =
    (s-m)^2*(3+y^2)/2 := by ring

theorem positive (a x y : ℝ) :
    a^2 + 2*a*x ≤ (a+x)^2+y^2 := by nlinarith [sq_nonneg x,sq_nonneg y]

theorem drift (x dx p dp : ℝ) : (x+dx)*(p+dp)-x*p = x*dp+dx*(p+dp) := by ring

theorem timing (p g x t : ℝ) (h : p=g*x) : p*t=x*(g*t) := by rw [h]; ring

theorem shift (a b q : ℝ) : (a+b)^2*q-a^2*q=b*(2*a+b)*q := by ring
#print axioms twins
#print axioms full
#print axioms split
#print axioms fixed
#print axioms sufficient
#print axioms channels
#print axioms projection
#print axioms floor
#print axioms shape
#print axioms positive
#print axioms drift
#print axioms timing
#print axioms shift
end Spin
