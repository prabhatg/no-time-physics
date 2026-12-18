import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Recoil
open Finset

theorem bond (x y : ℝ) :
    ((x^3+y^3)/12)*(y-x)-(y^4-x^4)/24=(x+y)*(y-x)^3/24 := by ring

theorem quadratic (x y : ℝ) :
    (x+y)/2*(y-x) - (y^2-x^2)/2 = 0 := by ring

theorem defect (s c : ℝ) (hs : 0<s) (hc : c<1) :
    0<2*s-2*s*c := by nlinarith

theorem resonance (energy a b v h : ℝ)
    (diff : a≠b) (nonzero : v≠0) :
    energy*h-h*energy+v*a-b*v ≠ 0 := by
  have hh : energy*h-h*energy+v*a-b*v=v*(a-b) := by ring
  rw [hh]
  exact mul_ne_zero nonzero (sub_ne_zero.mpr diff)

theorem exact_block (l w a e : ℝ) (hl : l≠0)
    (eq : e*a-a*e+l*w=0) : w=0 := by
  have h : l*w=0 := by linarith
  exact (mul_eq_zero.mp h).resolve_left hl

theorem density_change (e x : ℝ) : e*x-x*e=0 := by ring

theorem swap_to_gap (f : ℝ → ℝ → ℝ → ℝ)
    (swap : ∀ x y z u v w, x+u=y+v → f x y z+f u v w=0)
    (x y z : ℝ) : f x y z=f (x-y) 0 0 := by
  have h := swap x y z 0 (x-y) 0 (by ring)
  have g := swap (x-y) 0 0 0 (x-y) 0 (by ring)
  linarith

theorem cyclic_zero (g : ℝ → ℝ) (additive : ∀ x y, g (x+y) = g x+g y)
    (x : ℝ) (n : ℕ) (positive : 0<n) (cycle : g (n*x)=0) : g x=0 := by
  have h : ∀ k : ℕ, g (k*x)=k*g x := by
    intro k
    induction k with
    | zero =>
      simp
      have hh := additive 0 0
      simp at hh
      exact hh
    | succ k ih =>
      rw [Nat.cast_succ,add_mul,one_mul,additive,ih]; ring
  rw [h] at cycle
  exact (mul_eq_zero.mp cycle).resolve_left (by positivity)

-- Rank-one Hessian difference annihilates the two-dimensional tangent plane.
theorem minor (a b x y : ℝ) :
    (a*x)*(b*y)-(a*y)*(b*x)=0 := by ring

theorem symmetric_rank (a b c u v w : ℝ) (tr : a+b+c=0)
    (d : a*b=u^2) (e : a*c=v^2) (f : b*c=w^2) :
    a=0 ∧ b=0 ∧ c=0 ∧ u=0 ∧ v=0 ∧ w=0 := by
  have sum : a^2+b^2+c^2+2*u^2+2*v^2+2*w^2=0 := by
    nlinarith [congrArg (fun z : ℝ => z^2) tr]
  have sq : a^2=0 ∧ b^2=0 ∧ c^2=0 ∧ u^2=0 ∧ v^2=0 ∧ w^2=0 := by
    have ha := sq_nonneg a
    have hb := sq_nonneg b
    have hc := sq_nonneg c
    have hu := sq_nonneg u
    have hv := sq_nonneg v
    have hw := sq_nonneg w
    repeat' first | constructor | linarith
  simpa using sq

theorem isotropic (a b : ℝ) (m : (a-b)*(a-b)=0) : a=b := by
  nlinarith

-- Interaction contribution to Legendre current identity, one rod component.
theorem adm (g u v w x y z A B : ℝ) :
    g*(u*(y*B+z*A)+v*x*B+w*x*A)=
    g*(v*B+w*A)*x+g*u*B*y+g*u*A*z := by ring

theorem adm_sum {ι : Type} (s : Finset ι) (V X : ι → ℝ) (G : ι → ι → ℝ)
    (sym : ∀ i j, G i j=G j i) :
    ∑ i ∈ s, V i*(∑ j ∈ s, G i j * X j) =
    ∑ i ∈ s, X i*(∑ j ∈ s, G i j * V j) := by
  simp_rw [mul_sum]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [sym j i]
  ring

theorem lapse (N M dN dM a b : ℝ) :
    N*a*(M*b+dM)-M*a*(N*b+dN)=(N*dM-M*dN)*a := by ring

theorem branch (k m D g r : ℝ) (disc : D^2=m^2+4*g^2*r) :
    (k-(k+(m-D)/2))*(k+m-(k+(m-D)/2))=g^2*r := by nlinarith

theorem stable_wave (k m D g r : ℝ) (disc : D^2=m^2+4*g^2*r)
    (km : 0<k) (mm : 0<m) (h : g^2*r ≤ k^2) :
    0<k+(m-D)/2 := by
  nlinarith [mul_pos km mm]

theorem mechanical (p u j x y : ℝ) (before : p=u+x) (after : p=j+y) :
    j-u=x-y := by linarith

theorem detune (d u M : ℝ) :
    ((u+d)^2-u^2)/(2*M)=d*(2*u+d)/(2*M) := by ring

theorem product (h G m d V pi : ℝ) (hv : 0<V) (hm : 0<m)
    (rate : h=4*pi*G*m) :
    h*(d/(2*V*m))=2*pi*G*d/V := by
  rw [rate]
  field_simp
  ring

theorem enthalpy (p q R : ℝ) (h : R=p+q) : R-q=p := by linarith

theorem clock (n t : ℝ) : (2*n)*(t/2)=n*t := by ring

theorem distance (p l : ℝ) : (p/3)*(3*l)=p*l := by ring

theorem pair_variance {ι : Type} (s : Finset ι) (u : ι → ℝ) (b : ℝ) :
    2*b*(∑ i ∈ s, u i)-(s.card:ℝ)*b^2 ≤ ∑ i ∈ s, (u i)^2 := by
  rw [mul_sum, ← nsmul_eq_mul, ← sum_const, ← sum_sub_distrib]
  exact sum_le_sum (fun i _ => by nlinarith [sq_nonneg (u i-b)])

theorem entrained (A B l x y : ℝ) :
    A*x^2+B*y^2+l*(x-y)^2-2*l*x*(x-y) =
    (A-l)*x^2+(B+l)*y^2 := by ring

theorem invisible (w l : ℝ) (hw : 0<w) (hl : 0<l) :
    0 < w/(w+l) ∧ w/(w+l)<1 := by
  constructor
  · positivity
  · exact (div_lt_one (by positivity)).mpr (by linarith)

theorem eigen_split (e d g x : ℝ) :
    (e-x)*(e+d-x)-g^2=0 ↔ (2*x-2*e-d)^2=d^2+4*g^2 := by
  constructor <;> intro h <;> nlinarith only [h]

theorem speed_bound (v gap c w : ℝ) (hg : 0<gap)
    (variance : v^2+w≤v) (mix : gap*c≤w) :
    c≤v*(1-v)/gap := by
  rw [le_div_iff₀ hg]
  nlinarith

theorem saturated (v gap : ℝ) (hg : 3 ≤ gap) (h : gap/12 ≤ v*(1-v)) :
    v=1/2 ∧ gap=3 := by
  constructor <;> nlinarith [sq_nonneg (v-1/2)]

theorem kinetic_budget (u s : ℝ) (hs : 0<s)
    (hq : 3*u≤s) : 0 < s - u/2 := by linarith

theorem binding (a b G D : ℝ) :
    (a+b)-(a*(1+G*b/(2*D))+b*(1+G*a/(2*D)))= -(G*a*b/D) := by
  by_cases hd : D=0
  · simp [hd]
  field_simp
  ring

theorem conformal (e p g : ℝ) :
    (-8)*(-2*g*e)/p^5=16*g*(e/p^5) := by ring

end Recoil
#print axioms Recoil.bond
#print axioms Recoil.quadratic
#print axioms Recoil.defect
#print axioms Recoil.resonance
#print axioms Recoil.exact_block
#print axioms Recoil.density_change
#print axioms Recoil.swap_to_gap
#print axioms Recoil.cyclic_zero
#print axioms Recoil.minor
#print axioms Recoil.symmetric_rank
#print axioms Recoil.isotropic
#print axioms Recoil.adm
#print axioms Recoil.adm_sum
#print axioms Recoil.lapse
#print axioms Recoil.branch
#print axioms Recoil.stable_wave
#print axioms Recoil.mechanical
#print axioms Recoil.detune
#print axioms Recoil.product
#print axioms Recoil.enthalpy
#print axioms Recoil.clock
#print axioms Recoil.distance
#print axioms Recoil.pair_variance
#print axioms Recoil.entrained
#print axioms Recoil.invisible
#print axioms Recoil.eigen_split
#print axioms Recoil.speed_bound
#print axioms Recoil.saturated
#print axioms Recoil.kinetic_budget
#print axioms Recoil.binding
#print axioms Recoil.conformal
