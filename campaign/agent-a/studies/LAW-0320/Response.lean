import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Response
open Finset
variable {ι : Type} [Fintype ι]

-- Variational lower bound on omitted inverse moment, arbitrary finite omitted spectrum.
theorem trial (w z : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 < z i) (r : ℝ) :
    2*r*(∑ i,w i)-r^2*(∑ i,w i*z i) ≤ ∑ i,w i/z i := by
  rw [mul_sum,mul_sum,←sum_sub_distrib]
  apply sum_le_sum
  intro i _
  apply (le_div_iff₀ (hz i)).mpr
  nlinarith [mul_nonneg (hw i) (sq_nonneg (1-r*z i))]

theorem susceptibility (w z : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 < z i)
    (m : ℝ) (h : m=∑ i,w i*z i) (hp : 0<m) :
    (∑ i,w i)^2/m ≤ ∑ i,w i/z i := by
  have t := trial w z hw hz ((∑ i,w i)/m)
  rw [←h] at t
  convert t using 1
  field_simp
  ring

theorem upper (w z : ι → ℝ) (d : ℝ) (hd : 0<d) (hw : ∀ i, 0 ≤ w i)
    (hz : ∀ i, d ≤ z i) : (∑ i,w i/z i) ≤ (∑ i,w i)/d := by
  rw [div_eq_mul_inv, sum_mul]
  apply sum_le_sum
  intro i _
  rw [←div_eq_mul_inv]
  exact div_le_div_of_nonneg_left (hw i) hd (hz i)

theorem dipole (a l r x : ℝ) :
    a/2*((l+x)^2-(r+x)^2) = a/2*(l^2-r^2)+x*(a*l-a*r) := by ring

theorem curvature (a x : ℝ) :
    a/2*(x+1)^2+a/2*(x-1)^2-2*(a/2*x^2)=a := by ring

theorem missing (q full low high : ℝ) (h : full=low+high) :
    q^2*full-q^2*low=q^2*high := by rw [h];ring

theorem split_coupling (a b c g h : ℝ) (f : a+b+c=g) :
    a*h+b*h+c*h=g*h := by rw [←f];ring

-- Positive pole memory and reconstruction at a non-pole frequency.
theorem eliminate (a b d E u v : ℝ) (h : b*u+d*v=E*v) (nz : E≠d) :
    a*u+b*v=(a+b^2/(E-d))*u := by
  have ne : E-d≠0 := sub_ne_zero.mpr nz
  field_simp
  linear_combination -b*h

theorem response_cost (w z y : ℝ) (hp : 0<z) :
    z*y^2-2*w*y-(-(w^2/z)) = (z*y-w)^2/z := by field_simp;ring

theorem link_sum (H a b : ℝ) :
    2*a*H*b-a^2*H-H*b^2= -H*(a-b)^2 := by ring

-- A real symmetric projector described by a finite matrix.
theorem projector_row (p : ι → ι → ℝ) (sym : ∀ i j, p i j=p j i)
    (sq : ∀ i, (∑ j,p i j*p j i)=p i i) (i : ι) :
    (∑ j,(p i j)^2)=p i i := by
  conv => rhs; rw [←sq i]
  apply sum_congr rfl
  intro j _
  rw [sym j i,pow_two]

theorem read_exit (p x : ι → ℝ) (hp : ∀ i, p i ≤ 1)
    (hx : ∀ i, 0<x i) (h : ∑ i,x i*(1-p i)=0) (j : ι) : p j=1 := by
  have hj := single_le_sum (s:=univ) (f:=fun i => x i*(1-p i))
    (fun i _ => mul_nonneg (hx i).le (sub_nonneg.mpr (hp i))) (mem_univ j)
  rw [h] at hj
  apply le_antisymm (hp j)
  by_contra! hh
  exact (not_lt_of_ge hj) (mul_pos (hx j) (sub_pos.mpr hh))

theorem commutator (xy yx xqy yqx : ℝ) (h : xy+xqy=yx+yqx) :
    xy-yx=yqx-xqy := by linarith

theorem noise (x y : ℝ) : (x+y)^2-x^2-2*x*y=y^2 := by ring

theorem echoed (p x y : ℝ) :
    (1-(1-p)*x)^2+((1-p)*y)^2 = p^2+2*(1-p)*(1-x)+(1-p)^2*(x^2+y^2-1) := by ring

theorem metric_loss (x p : ℝ) (hx : x≠0) (hp : 0<p) :
    p^2/(p^2+x^2)<1 := by
  rw [div_lt_iff₀ (by positivity : 0<p^2+x^2)]
  nlinarith [sq_pos_of_ne_zero hx]

theorem same_offset (a b d : ℝ) (h : a=b) : (a+d)-(b+d)=0 := by rw [h];ring
end Response
#print axioms Response.trial
#print axioms Response.susceptibility
#print axioms Response.upper
#print axioms Response.dipole
#print axioms Response.curvature
#print axioms Response.missing
#print axioms Response.split_coupling
#print axioms Response.eliminate
#print axioms Response.response_cost
#print axioms Response.link_sum
#print axioms Response.projector_row
#print axioms Response.read_exit
#print axioms Response.commutator
#print axioms Response.noise
#print axioms Response.echoed
#print axioms Response.metric_loss
#print axioms Response.same_offset

-- Three observables of the same omitted spectrum. Factors of two correspond
-- to variance 2s in the phase kick and the second derivative convention.
theorem Response.heating_bound {ι : Type} [Fintype ι] (w z : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, 0 < z i)
    (h : 0 < ∑ i, w i*z i) :
    (2*∑ i,w i)^2 ≤ (2*∑ i,w i*z i)*(2*∑ i,w i/z i) := by
  have t := (div_le_iff₀ h).mp (Response.susceptibility w z hw hz _ rfl h)
  nlinarith

theorem Response.gauss_hop (x a : ℝ) : ((x-a)-x)^2=a^2 := by ring
theorem Response.pair_distinction (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    (a-b)^2<a^2+b^2 ∧ a^2+b^2<(a+b)^2 := by
  constructor <;> nlinarith [mul_pos ha hb]

theorem Response.work_channel (x y t : ℝ) :
    (1-t)*x+(1+t)*y-(x+y)=t*(y-x) := by ring

open Finset
theorem Response.entropy {ι : Type} [Fintype ι] (p d : ι → ℝ)
    (h : ∑ i,p i=1) :
    (∑ i, ∑ j,p i*p j*(d i-d j)^2)=
      2*((∑ i,p i*(d i)^2)-(∑ i,p i*d i)^2) := by
  have step (i : ι) : (∑ j,p i*p j*(d i-d j)^2) =
      p i*(d i)^2*(∑ j,p j) + p i*(∑ j,p j*(d j)^2) -
      (2*p i*d i)*(∑ j,p j*d j) := by
    rw [mul_sum,mul_sum,mul_sum,←sum_add_distrib,←sum_sub_distrib]
    apply sum_congr rfl
    intro j _
    ring
  simp_rw [step,h,mul_one]
  rw [sum_sub_distrib,sum_add_distrib,←sum_mul,←sum_mul,h]
  have b : ∑ i,2*p i*d i=2*∑ i,p i*d i := by simp_rw [mul_assoc];rw [mul_sum]
  rw [b]
  ring

#print axioms Response.heating_bound
#print axioms Response.gauss_hop
#print axioms Response.pair_distinction
#print axioms Response.work_channel
#print axioms Response.entropy
