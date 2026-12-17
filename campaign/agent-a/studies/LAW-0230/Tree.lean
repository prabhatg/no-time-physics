import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
namespace Tree
theorem kinetic (r h o e : ℝ) :
 (1-r)/2*((h+r*e+o)^2+(h+r*e-o)^2)+r*(h-(1-r)*e)^2 =
 h^2+(1-r)*o^2+r*(1-r)*e^2 := by ring
theorem mass (r h o e s : ℝ) :
 s*(1-r)/2*((h+r*e+o-(h-(1-r)*e))^2+(h+r*e-o-(h-(1-r)*e))^2) =
 s*(1-r)*(o^2+e^2) := by ring
theorem cubic (r h o e j u v : ℝ) :
 (1-r)/2*((h+r*e+o)*(j+r*v+u)+(h+r*e-o)*(j+r*v-u))+
 r*(h-(1-r)*e)*(j-(1-r)*v) =
 h*j+(1-r)*o*u+r*(1-r)*e*v := by ring
theorem total (p r s x y z q i j k : ℝ)
 (a : p*q*x+p*s*(x-y)=i) (b : r*q*y+p*s*(2*y-x-z)=j)
 (c : p*q*z+p*s*(z-y)=k) : q*(p*x+r*y+p*z)=i+j+k := by
 linear_combination a+b+c
theorem root (u v : ℝ) : (v-u)/2+(v-u)/2=v-u := by ring
theorem cross (q s t : ℝ) (hq : 0<q) (hs : 0<s) (ht : s<t) :
  1/q-t/(t-s)/(q+s)+s/(t-s)/(q+t) = s*t/(q*(q+s)*(q+t)) := by
 have hp : 0<t-s := by linarith
 have h : 0<t := by linarith
 field_simp
 ring
theorem screened (q s t : ℝ) (hq : 0<q) (hs : 0<s) (ht : 0<t) :
  0<s*t/((q+s)*(q+t)) ∧ s*t/((q+s)*(q+t))<1 := by
 constructor
 · positivity
 · rw [div_lt_iff₀ (by positivity)]
   nlinarith [mul_pos hq hs, mul_pos hq ht]
theorem unique (u v s t : ℝ) (h : s<t)
 (n : 1+u+v=0) (m : s*u+t*v=0) :
    u= -t/(t-s) ∧ v=s/(t-s) := by
 have e : t-s ≠ 0 := by linarith
 constructor
 · rw [eq_div_iff e]; linear_combination t*n - m
 · rw [eq_div_iff e]; linear_combination m - s*n
theorem slope (a b q : ℝ) :
 (1+q*a)^2-(1+q*b)^2=q*(a-b)*(2+q*(a+b)) := by ring
theorem spectralBound (s t k l : ℝ) (h : s<t)
 (hs : 0<s) (hl : l≤k) (hk : 0≤k) (c : t*(1-k)≥s*(1-l)) :
  0≤1-t/(t-s)*k+s/(t-s)*l ∧ 1-t/(t-s)*k+s/(t-s)*l≤1 := by
 have hp : 0<t-s := by linarith
 constructor
 · field_simp; rw [le_div_iff₀ hp]; linarith
 · field_simp; rw [div_le_iff₀ hp]; nlinarith [mul_nonneg hp.le hk,mul_le_mul_of_nonneg_left hl hs.le]
theorem static (u v : ℝ) (h : 1+u+v=0) :
 (1:ℝ)+4/3*(u+v)= -1/3 := by linarith
theorem split (q p c x y : ℝ) (a : p*q*x+c*(x-y)=1)
 (b : (1-p)*q*y+c*(y-x)=0) : q*(p*x+(1-p)*y)=1 := by
 linear_combination a+b
#print axioms kinetic
#print axioms mass
#print axioms cubic
#print axioms total
#print axioms root
#print axioms cross
#print axioms screened
#print axioms unique
#print axioms slope
#print axioms spectralBound
#print axioms static
#print axioms split
end Tree
