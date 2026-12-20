import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

import Mathlib.Tactic.LinearCombination
namespace Layers
noncomputable section
section
variable {R : Type*} [Ring R]
def hops (A : R) : ℕ → R
| 0 => 0
| n+1 => 1 + A * hops A n

theorem telescope (A : R) (n : ℕ) : (1-A)*hops A n = 1-A^n := by
  induction n with
  | zero => simp [hops]
  | succ n ih =>
    rw [hops, pow_succ']
    calc
      _ = 1-A + A*((1-A)*hops A n) := by noncomm_ring
      _ = _ := by rw [ih]; noncomm_ring

theorem finite_solve (A J : R) (n : ℕ) (h : A^n=0) :
    (1-A)*(hops A n * J) = J := by rw [← mul_assoc,telescope,h];simp

theorem unique (A X Y : R) (n : ℕ) (h : A^n=0)
    (e : (1-A)*X=(1-A)*Y) : X=Y := by
  have f : X-Y=A*(X-Y) := by
    have l : (1-A)*(X-Y)=0 := by rw [mul_sub,e,sub_self]
    rw [sub_mul,one_mul,sub_eq_zero] at l
    exact l
  have g (k : ℕ) : X-Y=A^k*(X-Y) := by
    induction k with
    | zero => simp
    | succ k ih => rw [pow_succ,mul_assoc,← f]; exact ih
  exact sub_eq_zero.mp (by rw [g n,h,zero_mul])

theorem intertwine (A B U : R) (e : U*A=B*U) (n : ℕ) :
    U*hops A n=hops B n*U := by
  induction n with
  | zero => simp [hops]
  | succ n ih =>
    rw [hops,hops,mul_add,add_mul,mul_one,one_mul,← mul_assoc,e,mul_assoc,ih,mul_assoc]
end

variable (a b c d x y m t u v : ℝ)

theorem amplification (e : x ≤ a + b*x) (h : b < 1) : x ≤ a/(1-b) := by
  apply (le_div_iff₀ (by linarith : 0 < 1-b)).mpr
  nlinarith

theorem smeared (e : (1+m)*x ≤ a + b*x) (h : b < 1+m) : x ≤ a/(1+m-b) := by
  apply (le_div_iff₀ (by linarith : 0 < 1+m-b)).mpr
  nlinarith

theorem mix (h : 0 ≤ m) : 6-6/(1+m)=6*m/(1+m) := by
  have hp : 0 < 1+m := by positivity
  field_simp
  ring

theorem energy (h : 0 ≤ m) (l : a^2=6/(1+m)) :
    0 ≤ x^2 - 2*a*x*y + 6*y^2 := by
  have hp : 0 ≤ (6-6/(1+m))*y^2 := by rw [mix m h]; positivity
  rw [← l] at hp
  nlinarith [sq_nonneg (x-a*y)]

theorem two_sided (e : a*x=b) (h : 1 ≤ a) (hb : 0 ≤ b) : x ≤ b := by
  by_contra! hc
  nlinarith

theorem mixed_inverse (h : a*x-b*y=u) (k : c*y-b*x=v) :
    (a*c-b^2)*x=c*u+b*v := by rw [← h,← k];ring

theorem charge (h : b ≠ 0) (e : x*b=b*y) : x=y := by
  apply mul_right_cancel₀ h
  rw [e,mul_comm]

theorem norm_sign (h : 2*a+b=2) : a+b=2-a := by linarith

theorem two_layers (h : 2*a+b=2) (e : a+b= -1) : a=3 ∧ b= -4 := by
  constructor <;> linarith

theorem sharp_limit (n : 16*a+8*b+6*c+5*d=16) (r : a+b+c+d=0)
    (s : 16*a+24*b+30*c+35*d=0) (w : a+2*b+3*c+4*d= -1) :
    a=5 ∧ b= -25 ∧ c=36 ∧ d= -16 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem window (e : t=m*x) :
    y+m*(x+(y+t)*a+(y+t)^2*b)=(y+t)*(1+m*(a+(y+t)*b)) := by rw [e]; ring

theorem no_extra (e : (y+t)*(1+m*a)=0) (h : -1 < m*a) : y= -t := by
  rcases mul_eq_zero.mp e with l | r <;> linarith

theorem cut (h : 0 < m) (q : a<0) (z : x ≠ t) : m*(x-t)^2*a<0 :=
  mul_neg_of_pos_of_neg (mul_pos h (sq_pos_of_ne_zero (sub_ne_zero.mpr z))) q

theorem spectral_sign (q : b ≤ 0) :
    0 ≤ -(b*(-u+m*a)-a*(m*b)) * (-u) := by
  nlinarith [mul_nonpos_of_nonpos_of_nonneg q (sq_nonneg u)]

theorem rate2 : (a*c/4 - ((2*a*c+c^2)+d)/2) =
    -(3*c*a/4 + c^2/2+d/2) := by ring

theorem age (h : 0 ≤ x) (k : x ≤ 173) (e : 0 ≤ a) :
    a*x^3 ≤ a*173^3 := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ h k 3) e

theorem top : (1563779597 : ℝ) > 10^9 := by norm_num

theorem dark (h : 0 ≤ m) (e : (3+m)*x=6) : x=6/(3+m) := by
  apply (eq_div_iff (by positivity : (3:ℝ)+m ≠ 0)).mpr
  rw [mul_comm,e]

theorem blind (h : x= (1-6/6)*y) : x=0 := by rw [h];ring

theorem ruler (a1 : 0 < a) (e : x*a=b) : x=b/a := by
  exact (eq_div_iff a1.ne').mpr e

theorem moment : (1/4:ℝ) - (25/2+10)/6 + (4*(25/2)+20)/7 -
    (6*(25/2)+15)/8 + (4*(25/2)+4)/9 -(25/2)/10 = 0 := by norm_num

theorem entropy (h : x < 0) (e : 0 < y) (k : 0<t) : 0 < (y-x)/t :=
  div_pos (by linarith) k

theorem gravity (e : x=y) : 2*(x-y)/(x+y)=0 := by rw [e];ring
end
end Layers
#print axioms Layers.telescope
#print axioms Layers.finite_solve
#print axioms Layers.unique
#print axioms Layers.intertwine
#print axioms Layers.amplification
#print axioms Layers.smeared
#print axioms Layers.mix
#print axioms Layers.energy
#print axioms Layers.two_sided
#print axioms Layers.mixed_inverse
#print axioms Layers.charge
#print axioms Layers.norm_sign
#print axioms Layers.two_layers
#print axioms Layers.sharp_limit
#print axioms Layers.window
#print axioms Layers.no_extra
#print axioms Layers.cut
#print axioms Layers.spectral_sign
#print axioms Layers.rate2
#print axioms Layers.age
#print axioms Layers.top
#print axioms Layers.dark
#print axioms Layers.blind
#print axioms Layers.ruler
#print axioms Layers.moment
#print axioms Layers.entropy
#print axioms Layers.gravity
