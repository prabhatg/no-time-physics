import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Response
variable {ι : Type} (F : Finset ι) (E P : ι → ℝ) (A : ι → ι → ℝ)
theorem forbidden (odd : ∀ i j, P i*A i j = -(A i j*P j))
    (unit : ∀ i, P i≠0)
    (sep : ∀ i j, E i=E j → P i=P j) (i j : ι) (eq : E i=E j) :
    A i j=0 := by
  have h := odd i j
  rw [←sep i j eq] at h
  exact (mul_eq_zero.mp (show P i*A i j=0 by linarith)).resolve_left (unit i)
theorem no_deficit (odd : ∀ i j, P i*A i j = -(A i j*P j))
    (unit : ∀ i, P i≠0)
    (sep : ∀ i j, E i=E j → P i=P j) (p : ι → ℝ) :
    (∑ i ∈ F, ∑ j ∈ F, if E i=E j then p i*(A i j)^2 else 0) = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  apply Finset.sum_eq_zero
  intro j _
  split
  · next h => rw [forbidden E P A odd unit sep i j h];ring
  · rfl
variable (w f : ι → ℝ) (a b c x y h k g t u v r d q m : ℝ)
theorem excess (hw : ∀ i ∈ F, 0≤w i) :
    k≤k+∑ i ∈ F, w i*(f i)^2 := by
  exact le_add_of_nonneg_right (Finset.sum_nonneg fun i hi =>
    mul_nonneg (hw i hi) (sq_nonneg _))
theorem upper (hw : ∀ i ∈ F, 0≤w i) (hf : ∀ i ∈ F, (f i)^2 ≤ 1) :
    (∑ i ∈ F, w i*(f i)^2) ≤ ∑ i ∈ F,w i :=
  Finset.sum_le_sum fun i hi => mul_le_of_le_one_right (hw i hi) (hf i hi)
theorem cyclic (hw : ∀ i ∈ F, 0≤w i) (z : ι → ℝ) :
    0≤∑ i ∈ F, 4*w i*(f i)^2*(z i)^2 := by
  apply Finset.sum_nonneg
  intro i hi
  have hp := hw i hi
  positivity
theorem near_conserved 
    (hq : 0<q) (hb : 0≤b)
    (tri : c≤b*q+g*t*a*v/4) :
    (max 0 (c-g*t*a*v/4))^2/q^2 ≤ b^2 := by
  have bd : max 0 (c-g*t*a*v/4) ≤ b*q :=
    max_le (mul_nonneg hb hq.le) (by linarith)
  rw [div_le_iff₀ (by positivity : 0<q^2),←mul_pow]
  exact pow_le_pow_left₀ (le_max_left _ _) bd _
theorem filter_bound (hs : a^2≤1) :
    (a/t)^2≤1/t^2 := by
  rw [div_pow]
  exact div_le_div_of_nonneg_right hs (sq_nonneg _)
theorem support_cancel : (k+x-a)-(k+x-b)=b-a := by ring
theorem offset_flip (hc : -k<c) : 0<k+c := by linarith
theorem mixed (p : ℝ) :
    p*(a+b)^2-p*(a-b)^2=4*p*a*b := by ring
theorem dark (ha : 0<a) (hd : 0<d) (hu : 0<u) : u/(a+d)<u/a := by
  exact div_lt_div_of_pos_left hu ha (by linarith)
theorem bridge_det : (-x-r)*((-r)*(x-r)-g*g)-g*(g*(x-r)) =
    -r*(r^2-(x^2+2*g^2)) := by ring
theorem transfer (n : 2*g^2=a^2) (hr : r≠0) :
    (2*g^2/r^2)^2 = (a/r)^4 := by rw [n];field_simp;ring
theorem delay_square (hg : 0<g) (hr : g≤r) : 2*g/(r+g)≤1 := by
  rw [div_le_iff₀ (by linarith : 0<r+g)]
  linarith
theorem coupled (hx : y= -(x+k)*u) (hy : (x+d)*y= -d*a*u) :
    ((x+k)*(x+d)-d*a)*u=0 := by
  rw [hx] at hy
  linarith
theorem closed_energy (h1 : v= -k*x-y) (h2 : r=u*y) :
    u*v+k*x*u+r=0 := by rw [h1,h2];ring
theorem shell (hn : 0<t) : (8*t^3)/(t^4)^2=8/t^5 := by field_simp;ring
theorem nested : (a-b)*(c-d)=a*c-a*d-b*c+b*d := by ring
theorem clock (hr : r≠0) : t/r*(r*a)=t*a := by field_simp;ring
theorem length (hd : d≠0) : x*d*(q/d)=x*q := by field_simp;ring
end Response
#print axioms Response.forbidden
#print axioms Response.no_deficit
#print axioms Response.excess
#print axioms Response.upper
#print axioms Response.cyclic
#print axioms Response.near_conserved
#print axioms Response.filter_bound
#print axioms Response.support_cancel
#print axioms Response.offset_flip
#print axioms Response.mixed
#print axioms Response.dark
#print axioms Response.bridge_det
#print axioms Response.transfer
#print axioms Response.delay_square
#print axioms Response.coupled
#print axioms Response.closed_energy
#print axioms Response.shell
#print axioms Response.nested
#print axioms Response.clock
#print axioms Response.length
