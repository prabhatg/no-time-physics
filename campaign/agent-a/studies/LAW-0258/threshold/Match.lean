import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
namespace Threshold

theorem cascade (t b c g r i j : ℝ)
    (h : 23*i=21*r+2*t) (k : 25*j=23*i+2*b) (l : 27*g=25*j+2*c) :
    27*g=21*r+2*(t+b+c) := by linarith
theorem scaled (g v : ℝ) (h : 27*g=21*v+2*(v+v+v)) : g=v := by linarith
theorem fixed (g : ℝ) (h : 27*g=21*0+2*(1+1+1)) : g=2/9 := by linarith
theorem photon (r h g : ℝ) (p : 27*g=21*r+6*h) :
    6*(h-r)+2*(g-r)=58/9*(h-r) := by linarith
theorem metric (v m n e d : ℝ) :
    v+(v-v)*m+(v-v)*n+(v-v)*e+0*d=v := by ring
theorem orientation (u v w x a b : ℝ) (h : a*u+b*v=0) :
    (a*w+b*x)*v=a*(w*v-u*x) := by linear_combination x*h
theorem holdout (u v w x a b : ℝ) (h : a*u+b*v=0) (s : a*w+b*x=0)
    (l : 0<a) (k : 0<w*v-u*x) : False := by
  have z := orientation u v w x a b h
  rw [s,zero_mul] at z
  exact (ne_of_gt (mul_pos l k)) z.symm
theorem normalized (u v w x a b g : ℝ) (h : a*u+b*v=0) :
    (g+a*w+b*x)*v=(g+a*w)*v-a*u*x := by linear_combination x*h
theorem linearBox (x y u v l t : ℝ)
    (a : x ≤ l*u) (b : y ≤ l*v) (p : 0 ≤ t) (q : t ≤ 1) :
    (1-t)*x+t*y ≤ l*((1-t)*u+t*v) := by
  linarith [mul_le_mul_of_nonneg_left a (sub_nonneg.mpr q),mul_le_mul_of_nonneg_left b p]
theorem ratio (x y r s : ℝ) (h : x=r*y) (j : 0≤r) (k : r≤s) :
    x^2 ≤ s^2*y^2 := by
  rw [h, mul_pow]
  exact mul_le_mul_of_nonneg_right (by nlinarith) (sq_nonneg y)
theorem blind (u d z f : ℝ) (hd : d≠0) :
    u*f*(1-2*z)+(2*u/d)*(d*f*z)=u*f := by field_simp; ring
theorem rankLaw (a b c d t : ℝ) :
    (a*(1-t)+b*(1+t))*c*d=((a+b)-t*(a-b))*c*d := by ring
theorem critical (a b t : ℝ) (h : t*(a-b)=a+b) :
    a*(1-t)+b*(1+t)=0 := by linarith
theorem clockNull (x : ℝ) (h : -(695:ℝ)/100*x=0) : x=0 := by linarith
theorem blindRecoil (a b c : ℝ) (h : a-b=0) : a-c=b-c := by linarith
theorem cancellation (a b g : ℝ) (h : g ≠ 0) : (g*a)/(g*b)=a/b := by
  exact mul_div_mul_left a b h

theorem independent (h i l e c₀ c₁ c₃ c₄ c₅ c₆ c₇ c₈ : ℝ)
    (a : c₁ ≠ 0) (b : c₈ ≠ 0) (c : c₄ ≠ 0) (d : c₅ ≠ 0)
    (u : h*c₁=0) (v : h*c₃ + e*c₈=0)
    (f : h*c₀ + i*c₄ + e*c₆=0) (z : -2*i*c₄ + l*c₅ + e*c₇=0) :
    h=0 ∧ e=0 ∧ i=0 ∧ l=0 := by
  have hh := (mul_eq_zero.mp u).resolve_right a
  rw [hh,zero_mul,zero_add] at v
  have ee := (mul_eq_zero.mp v).resolve_right b
  rw [hh,ee,zero_mul,zero_mul,zero_add,add_zero] at f
  have ii := (mul_eq_zero.mp f).resolve_right c
  rw [ii,ee,mul_zero,zero_mul,zero_mul,zero_add,add_zero] at z
  exact ⟨hh,ee,ii,(mul_eq_zero.mp z).resolve_right d⟩

#print axioms cascade
#print axioms scaled
#print axioms fixed
#print axioms photon
#print axioms metric
#print axioms orientation
#print axioms holdout
#print axioms normalized
#print axioms linearBox
#print axioms ratio
#print axioms blind
#print axioms rankLaw
#print axioms critical
#print axioms clockNull
#print axioms blindRecoil
#print axioms cancellation
#print axioms independent
end Threshold
