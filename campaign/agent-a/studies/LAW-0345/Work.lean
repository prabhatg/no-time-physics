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
namespace L
noncomputable section
open Finset
variable (a b c d x y z t p u v w g s r : ℝ)
-- A signed difference on any finite distinct set of folded frequencies.
theorem finiteUnique (S : Finset ℝ) (f : ℝ → ℝ)
    (h : ∀ n : ℕ, n < S.card → ∑ i ∈ S, f i * i^n = 0) :
    ∀ i ∈ S, f i = 0 := by
  classical
  induction S using Finset.induction_on generalizing f with
  | empty => simp
  | @insert a S ha ih =>
    rw [card_insert_of_not_mem ha] at h
    have aux : ∀ i ∈ S, (i-a)*f i = 0 := by
      apply ih (fun i => (i-a)*f i)
      intro n hn
      have hv := h (n+1) (by omega)
      have hu := h n (by omega)
      rw [sum_insert ha] at hv hu
      calc
        _ = (∑ i ∈ S, f i * i^(n+1)) - a*(∑ i ∈ S, f i * i^n) := by
          rw [mul_sum, ← sum_sub_distrib]
          apply sum_congr rfl
          intro i _
          rw [pow_succ]; ring
        _ = 0 := by rw [pow_succ] at hv; linear_combination hv - a*hu
    have hs : ∀ i ∈ S, f i = 0 := by
      intro i hi
      exact (mul_eq_zero.mp (aux i hi)).resolve_left (sub_ne_zero.mpr (by
        intro e; subst i; contradiction))
    intro i hi
    rcases mem_insert.mp hi with rfl | hmem
    · have hc := h 0 (by omega)
      rw [sum_insert ha] at hc
      simp only [pow_zero, mul_one] at hc
      rw [sum_eq_zero hs, add_zero] at hc
      exact hc
    · exact hs i hmem

theorem gram (F : Finset ℕ) (v k : ℕ → ℝ) :
    ∑ i ∈ F, (k i - t)^2*v i^2 =
    (∑ i ∈ F, k i^2*v i^2) - 2*t*(∑ i ∈ F, k i*v i^2) + t^2*(∑ i ∈ F, v i^2) := by
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intros; ring
theorem rigid (F : Finset ℕ) (v k : ℕ → ℝ)
    (h : ∑ i ∈ F, (k i - t)^2*v i^2 = 0) (i : ℕ) (hi : i ∈ F) (hv : v i ≠ 0) :
    k i = t := by
  have he := (sum_eq_zero_iff_of_nonneg (fun j (_ : j ∈ F) =>
    mul_nonneg (sq_nonneg (k j - t)) (sq_nonneg (v j)))).mp h i hi
  have hz := (mul_eq_zero.mp he).resolve_right (pow_ne_zero 2 hv)
  exact sub_eq_zero.mp (by by_contra hne; exact pow_ne_zero 2 hne hz)
theorem gramVanishing (ha : a ≠ 0) (e : c*a=b^2) :
    c-2*(b/a)*b+(b/a)^2*a=0 := by field_simp; nlinarith
theorem pair (w z : ℝ) :
    (w+z)*(w*x^2+z*y^2)-(w*x+z*y)^2=w*z*(x-y)^2 := by ring
theorem recursion : (2*c)*(2*c*b)-b=(4*c^2-1)*b := by ring
theorem bridge (hs : s ≠ 0) (hw : w ≠ 0) (hb : b=s/w) :
    b/(2*s)=1/(2*w) := by rw [hb];field_simp;ring
theorem aliasWeights : (a+b-c)+(a-b+c)+(-a+b+c)=a+b+c := by ring
theorem aliasGap : 3/(2*w) = 3*(1/(2*w)) := by ring
theorem tail (hu : 0 ≤ u) (hc : -1 ≤ c) (hc' : c ≤ 1) :
    (1-u)^2 ≤ 1-2*u*c+u^2 ∧ 1-2*u*c+u^2 ≤ (1+u)^2 := by
  constructor <;> nlinarith
theorem dual (h : 0 < s) :
    s^2/(s^2+w^2)+w^2/(s^2+w^2)=1 := by
  rw [← add_div, div_self (by positivity)]
theorem gapUpper (h : 0 < w) : w/(s^2+w^2) ≤ 1/w := by
  rw [div_le_div_iff₀ (by positivity) h];nlinarith [sq_nonneg s]
theorem curvatureDifference : 12*(1/2-1/6:ℝ)=4 := by norm_num
theorem noSharedXi (h : y=x+v/6) (k : y=x+v/2) : v=0 := by linarith
theorem shiftInvariant :
    (a+x+3*y)-2*(b+x+2*y)+(c+x+y)=a-2*b+c := by ring
theorem secondTest (h1 : a=x+y) (h2 : b=x+2*y) (h3 : c=x+3*y) :
    c-2*b+a=0 := by linarith
theorem rowSubtract : (1:ℝ)-9+8*2-4/3*6=0 := by norm_num
theorem kernelSlope :
  (1-y)*(1-9*y+8*y^2-4*y^3/3)+y*(-9+16*y-4*y^2)=
  1-19*y+33*y^2-40*y^3/3+4*y^4/3 := by ring
theorem slopeBudget : (1:ℝ)+19+33*2+40/3*6+4/3*24=198 := by norm_num
theorem actionSource :
    2*(a*(1-x))-2*a*y=2*a*(1-x-y) := by ring
theorem actionBound (ha : 0 ≤ a) (hx : x ≤ 35*t) (hy : y ≤ 198*t) :
    2*a*(1-233*t) ≤ 2*a*(1-x-y) := by
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  linarith
theorem echoBudget (hq : 0 < x) (hm : x*y=6) :
    1/(200*x)=y/1200 := by field_simp;linarith
theorem stencil (h : a+b+c=0) (k : a=c) : b = -2*a := by linarith
theorem gauge (j : x < 1) : x/3 < 1/3 := by linarith
theorem twoSpecies : 3*(1-(2*x+x^2)/3)=(1-x)*(3+x) := by ring
theorem energySign : (x+y)-(x-y)=2*y := by ring
theorem schur (ha : a ≠ 0) (hb : b ≠ 0) :
    (x-y^2/b)-(x-y^2/a)=(b-a)*y^2/(a*b) := by field_simp;ring
-- P is the filtered port, Q its adjoint, H the least-squares frequency square,
-- J its adjoint. No commuting of the stiffness and the port projector.
theorem matrixDefect {R : Type*} [Ring R] (P Q K H J : R)
    (normal : Q*K*P=Q*P*H) :
    (Q*K-J*Q)*(K*P-P*H)=Q*K*K*P-Q*K*P*H := by
  have hz : J*(Q*K*P-Q*P*H)=0 := by rw [normal,sub_self,mul_zero]
  calc
    _ = Q*K*K*P-Q*K*P*H-J*(Q*K*P-Q*P*H) := by noncomm_ring
    _ = _ := by rw [hz,sub_zero]
theorem allPowers {R : Type*} [Ring R] (P K H : R) (invariant : K*P=P*H)
    (n : ℕ) : K^n*P=P*H^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ,pow_succ,mul_assoc,invariant,←mul_assoc,ih,mul_assoc]
theorem rowNoMatch (hq : 8 ≤ x) (hf : x^4*y ≤ 2442) : y < 3/5 := by
  have h2 : (64:ℝ) ≤ x^2 := by nlinarith
  have h4 : (4096:ℝ) ≤ x^4 := by nlinarith [sq_nonneg (x^2-64)]
  by_contra! hh
  nlinarith [mul_le_mul_of_nonneg_right h4 (by linarith : 0 ≤ y)]
-- t is the probability of any incident edge. x is the squared-mean-normalized
-- second moment. Cauchy on non-empty trials gives 1 ≤ x*t.
theorem emptyBound (h : 0 < t) (k : 1 ≤ x*t) : (1-t)/t ≤ x-1 := by
  rw [div_le_iff₀ h]; nlinarith
theorem countTransfer (h : 0 < x) (k : x*y=6) : 1/(2*x)=y/12 := by
  field_simp;linarith
theorem subcritical (h : 0 ≤ x) (k : x ≤ 3/10) (e : 12*y=x^2) :
    y ≤ 3/400 := by nlinarith
theorem extinctDepth (n : ℕ) :
    (1-a)*(∑ i ∈ range n, a^i) = 1-a^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ,mul_add,ih,pow_succ];ring
end
end L
#print axioms L.finiteUnique
#print axioms L.gram
#print axioms L.rigid
#print axioms L.gramVanishing
#print axioms L.pair
#print axioms L.recursion
#print axioms L.bridge
#print axioms L.aliasWeights
#print axioms L.aliasGap
#print axioms L.tail
#print axioms L.dual
#print axioms L.gapUpper
#print axioms L.curvatureDifference
#print axioms L.noSharedXi
#print axioms L.shiftInvariant
#print axioms L.secondTest
#print axioms L.rowSubtract
#print axioms L.kernelSlope
#print axioms L.slopeBudget
#print axioms L.actionSource
#print axioms L.actionBound
#print axioms L.echoBudget
#print axioms L.stencil
#print axioms L.gauge
#print axioms L.twoSpecies
#print axioms L.energySign
#print axioms L.schur
#print axioms L.matrixDefect
#print axioms L.allPowers
#print axioms L.rowNoMatch
#print axioms L.emptyBound
#print axioms L.countTransfer
#print axioms L.subcritical
#print axioms L.extinctDepth
