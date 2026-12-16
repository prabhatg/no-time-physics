import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open MeasureTheory
noncomputable section
namespace Flux

def P (t : ℝ) := t/3 + 4*t^2/15

theorem source (s x : ℝ) :
    2*(2*(-2*s*x)^2-(-2*s)*(1-s*x^2)) = 4*s+12*s^2*x^2 := by ring

theorem moment (u v : ℝ) :
    (∫ z in (0:ℝ)..1, (u*z-u/2)^2+(v*z^2-v/3)^2) =
    u^2/12 + 4*v^2/45 := by
  let F := fun z : ℝ => u^2*(z^3/3-z^2/2+z/4)+v^2*(z^5/5-2*z^3/9+z/9)
  have e : (∫ z in (0:ℝ)..1, (u*z-u/2)^2+(v*z^2-v/3)^2) = F 1-F 0 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro t _
      have h := hasDerivAt_id' t
      convert ((((h.pow 3).div_const 3 |>.sub ((h.pow 2).div_const 2) |>.add
        (h.div_const 4)).const_mul (u^2)).add
        ((((h.pow 5).div_const 5).sub (((h.pow 3).const_mul 2).div_const 9) |>.add
        (h.div_const 9)).const_mul (v^2))) using 1
      ring
    · apply ContinuousOn.intervalIntegrable
      fun_prop
  rw [e]
  unfold F
  ring

theorem response (K t u v h : ℝ)
    (hu : K*u^2=4*t-K*h) (hv : K*v^2=3*t^2) :
    K*(u^2/12+4*v^2/45) = P t-K*h/12 := by
  unfold P
  linarith

theorem switched (K x y r w h : ℝ)
    (a : K*r=P x-K*h/12) (b : K*w=P y-K*h/12) (n : r≠w) :
    (P x-P y)/(r-w)=K := by
  apply (div_eq_iff (sub_ne_zero.mpr n)).mpr
  linarith

theorem nested (K t r w h : ℝ)
    (a : K*r=P t-K*h/12) (b : K*w=P (t/4)-K*h/48) :
    K*(r-4*w)=t^2/5 ∧ K*(16*w-r)=t-K*h/4 := by
  unfold P at *
  constructor <;> linarith

theorem clone (K L f h : ℝ) (p : 0<L) (q : L≤K) (a : 0≤f) (b : 0≤h) :
    ∃ j : ℝ, 0≤j ∧ L*(f+j)=K*(f+h) := by
  refine ⟨((K-L)*f+K*h)/L, div_nonneg (add_nonneg (mul_nonneg
    (sub_nonneg.mpr q) a) (mul_nonneg (le_trans p.le q) b)) p.le, ?_⟩
  field_simp
  ring

theorem bound (K f h S : ℝ) (a : 0<K) (b : 0<f) (c : 0≤h) (e : K*(f+h)=S) :
    K≤S/f := by
  apply (le_div_iff₀ b).mpr
  nlinarith

theorem blind (p a b : ℝ) :
    ((p*a-(1-p)*b)+(p*b-(1-p)*a))/2 = (2*p-1)*((a+b)/2) := by ring

theorem adversary (p r e a b : ℝ) (h : p*a=e*r) (k : (1-p)*b=e*(1-r)) :
    p*a+(1-p)*b=e ∧ p*a-(1-p)*b=e*(2*r-1) := by constructor <;> linarith

theorem error (K x y u v : ℝ) (p : 0<y)
    (a : |x-K*y| ≤ u) (b : u ≤ v*y) : |x/y-K| ≤ v := by
  rw [div_sub' p.ne', abs_div, abs_of_pos p]
  apply (div_le_iff₀ p).mpr
  rw [mul_comm y K]
  exact a.trans b

#print axioms source
#print axioms moment
#print axioms response
#print axioms switched
#print axioms nested
#print axioms clone
#print axioms bound
#print axioms blind
#print axioms adversary
#print axioms error
end Flux

namespace Flux
theorem identifiedSet {ι : Type} (f S : ι → ℝ) (K : ℝ) (p : 0<K) :
    (∃ h : ι → ℝ, ∀ i, 0 ≤ h i ∧ K*(f i+h i)=S i) ↔
      ∀ i, K*f i ≤ S i := by
  constructor
  · rintro ⟨h,w⟩ i
    have e := (w i).2
    nlinarith [mul_nonneg p.le (w i).1]
  · intro h
    refine ⟨fun i => (S i-K*f i)/K, ?_⟩
    intro i
    refine ⟨div_nonneg (sub_nonneg.mpr (h i)) p.le, ?_⟩
    field_simp
    ring

theorem sensitivity (x y : ℝ) (a : 0≤x) (b : x≤1/4)
    (c : 0≤y) (d : y≤1/4) : |P x - P y| ≤ 7/15*|x-y| := by
  have h : P x-P y = (1/3+4*(x+y)/15)*(x-y) := by unfold P; ring
  rw [h, abs_mul, abs_of_nonneg (show 0≤1/3+4*(x+y)/15 by linarith)]
  exact mul_le_mul_of_nonneg_right (by linarith) (abs_nonneg _)

#print axioms identifiedSet
#print axioms sensitivity
end Flux

namespace Flux
open Finset
-- Apply to a positive quadrature over endpoint pairs.
theorem capacity {ι : Type} (I : Finset ι) (w v c : ι → ℝ) (K : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (h : ∀ i ∈ I, K*v i ≤ c i)
    (pos : 0 < ∑ i ∈ I, w i*v i) :
    K ≤ (∑ i ∈ I, w i*c i)/(∑ i ∈ I, w i*v i) := by
  apply (le_div_iff₀ pos).mpr
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (h i hi) (hw i hi)

theorem centroid (v a b c : ℝ) (h : v = (a+b)/2 + c/4) :
    4*v-2*(a+b)=c := by linarith

#print axioms capacity
#print axioms centroid
end Flux
