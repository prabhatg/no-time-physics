import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset
namespace Record

theorem energy (e p : ℝ) : e*(1-p)+e*p=e := by ring
theorem finite (n p e B : ℝ) (he : 0<e) (hn : 0<n) (h : n*p*e ≤ B) :
    p≤B/(n*e) := by
  rw [le_div_iff₀ (by positivity)]
  nlinarith only [h]
theorem passive (e f n p : ℝ) (he : 0<e) (hf : 0≤f) (hn : 0<n) (hp : 0<p)
    (budget : f+n*p*e ≤ 0) : False := by
  linarith [show 0<n*p*e by positivity]

-- A spacelike predecessor supplies a factor cos(2 g_i g_j D_ij).
theorem noSignal (g h q D : ℝ) (F : ℝ → ℝ) (un : F 0 = 1) (sp : D=0) :
    (1-q*F (2*g*h*D))/2 = (1-q)/2 := by rw [sp,mul_zero,un,mul_one]

-- In the unconditioned channel the two spacelike probe choices commute.
theorem commuting {R : Type} [Monoid R] (A Ad B Bd Z : R)
    (a : Ad*A=1) (b : A*B=B*A) (c : Ad*Bd=Bd*Ad) (d : A*Z=Z*A) :
    Ad*(Bd*Z*B)*A=Bd*Z*B := by
  calc
    _ = Ad*Bd*Z*(B*A) := by simp only [mul_assoc]
    _ = Bd*Ad*Z*(A*B) := by rw [b,c]
    _ = Bd*Ad*(A*Z)*B := by rw [d];simp only [mul_assoc]
    _ = Bd*(Ad*A)*Z*B := by simp only [mul_assoc]
    _ = _ := by rw [a,mul_one]

theorem gauss (l r c d p : ℝ) (h : r-l=c+d) :
    r-l=(c-p)+(d+p) := by linarith
theorem exchange (u v a b : ℝ) (h : a^2+b^2=1) :
    (a*u-b*v)^2+(b*u+a*v)^2=u^2+v^2 := by
  nlinarith only [congrArg (fun z : ℝ => z*(u^2+v^2)) h]

theorem pointer (p c s : ℝ) (h : c^2+s^2=1) :
    (p*c+(1-p)*c)=c ∧ (2*p-1)^2*s^2=(2*p-1)^2*(1-c^2) := by
  constructor
  · ring
  · rw [show s^2=1-c^2 by linarith]

theorem cost (t z c : ℝ) : -t*z*c-(-t*z)=t*z*(1-c) := by ring

theorem resistance {α : Type} [Fintype α] (w x : α → ℝ) (p : ∀ i,0<w i)
    (d r : ℝ) (sd : ∑ i,x i=d) (sr : ∑ i,1/w i=r) (hr : 0<r) :
    d^2 ≤ r*∑ i,w i*(x i)^2 := by
  have e (i : α) : w i*(r*x i-d/w i)^2 =
      r^2*(w i*x i^2)-2*r*d*x i+d^2*(1/w i) := by
    have hi := p i
    field_simp
    ring
  have a : 0≤∑ i,w i*(r*x i-d/w i)^2 := sum_nonneg fun i _ => mul_nonneg (p i).le (sq_nonneg _)
  simp_rw [e,sum_add_distrib,sum_sub_distrib,← mul_sum,sd,sr] at a
  apply le_of_mul_le_mul_left _ hr
  nlinarith only [a]

theorem spectator (z : ℝ) (lo : 0≤z) (hi : z<1) :
    3*(2*z^2-1)-2*z-(4*z^3-3*z)<0 := by
  have p : 0<3+2*z-4*z^2 := by nlinarith
  nlinarith only [mul_pos (sub_pos.mpr hi) p]

theorem even (n : ℝ) : (n/4+n/4)=n/2 := by ring
theorem ruler (x y w r : ℝ) (a : x*y=w) (b : x=r*y) :
    x^2=w*r ∧ r*y^2=w := by rw [←a,b];constructor <;> ring
theorem stiffness (n : ℝ) (p : 0<n) (k : ℝ) (h : k<6*n) :
    0<6-k/n := by rw [sub_pos,div_lt_iff₀ p];exact h
end Record
#print axioms Record.energy
#print axioms Record.finite
#print axioms Record.passive
#print axioms Record.noSignal
#print axioms Record.commuting
#print axioms Record.gauss
#print axioms Record.exchange
#print axioms Record.pointer
#print axioms Record.cost
#print axioms Record.resistance
#print axioms Record.spectator
#print axioms Record.even
#print axioms Record.ruler
#print axioms Record.stiffness
