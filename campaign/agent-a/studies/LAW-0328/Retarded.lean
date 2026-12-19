import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Retarded
variable {E R : Type} [Preorder E]
def PastEq (a b : E → R) (x : E) := ∀ y, y ≤ x → a y=b y

theorem restriction {a b : E → R} {x y : E} (h : PastEq a b x) (g : y ≤ x) :
    PastEq a b y := fun z k => h z (le_trans k g)

def Local (f : (E → R) → E → R) := ∀ a b x, PastEq a b x → f a x=f b x

def run (f : (E → R) → E → R) (a : E → R) : ℕ → E → R
| 0 => a
| n+1 => f (run f a n)

theorem propagation (f : (E → R) → E → R) (hf : Local f)
    (a b : E → R) (x : E) (h : PastEq a b x) (n : ℕ) :
    PastEq (run f a n) (run f b n) x := by
  induction n with
  | zero => exact h
  | succ n ih =>
    intro y g
    exact hf _ _ y (restriction ih g)

theorem no_signal (f : (E → R) → E → R) (hf : Local f)
    (a b : E → R) (x z : E) (far : ¬ z ≤ x)
    (same : ∀ y, y ≠ z → a y=b y) (n : ℕ)
    (obs : (E → R) → ℝ) (rel : ∀ v w, PastEq v w x → obs v=obs w) :
    obs (run f a n)=obs (run f b n) := by
  apply rel
  apply propagation f hf a b x _ n
  intro y hy
  apply same
  intro h
  exact far (h ▸ hy)

theorem common_ratio (a b c : ℝ) (h : c ≠ 0) : c*a/(c*b)=a/b := by
  exact mul_div_mul_left a b h

variable {ι κ : Type} (F : Finset ι) (G : Finset κ)
theorem noise_psd (X : ι → κ → ℝ) (w : ι → ℝ) :
    0 ≤ ∑ i ∈ F, ∑ j ∈ F, w i*w j*(∑ k ∈ G, X i k*X j k) := by
  calc
    _ ≤ ∑ k ∈ G, (∑ i ∈ F, w i*X i k)^2 := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
    _ = _ := by
      simp only [pow_two,Finset.sum_mul,Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro j _
      apply Finset.sum_congr rfl
      intro k _
      ring

theorem gaussian_response (u A a x : ℝ) :
    (1+a*(1+x))*(A+3*A*a*(1+x)) * u/2 -
    ((1+a)*(A+3*A*a)+(4+6*a)*A*a*x)*u/2 = 3*u*A/2*a^2*x^2 := by ring

theorem linear_absence (P X : ι → ℝ) (a b : ℝ) (p : ∑ i ∈ F, P i=1)
    (m : ∑ i ∈ F, P i*X i=0) : ∑ i ∈ F, P i*(a+b*X i) = a := by
  calc
    _ = ∑ i ∈ F, (a*P i+b*(P i*X i)) := by
      apply Finset.sum_congr rfl
      intros
      ring
    _ = _ := by rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,p,m];ring
end Retarded
#print axioms Retarded.restriction
#print axioms Retarded.propagation
#print axioms Retarded.no_signal
#print axioms Retarded.common_ratio
#print axioms Retarded.noise_psd
#print axioms Retarded.gaussian_response
#print axioms Retarded.linear_absence
