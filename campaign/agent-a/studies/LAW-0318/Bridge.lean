import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Topology.Algebra.InfiniteSum.Basic
namespace Bridge
open Finset

-- The entries may be summed over an infinite electric lattice.
theorem infinite_entry {I : Type} (r : I ≃ I) (g f : I → ℝ) (d : ℝ)
    (hf : Summable f) (_hg : Summable g)
    (pair : ∀ i, f i + f (r i) = g i*d) :
    ∑' i, f i = (∑' i, g i)*d/2 := by
  have hs : Summable (fun i => f (r i)) := r.summable_iff.mpr hf
  have heq : ∑' i, (f i + f (r i)) = ∑' i, g i*d := by
    exact tsum_congr pair
  rw [hf.tsum_add hs, r.tsum_eq f, tsum_mul_right] at heq
  linarith

theorem vector_pair {I : Type} [Fintype I] (x p q w : I → ℝ) :
    (∑ i, w i*(x i ^ 2-(x i-q i)^2)/2) +
    (∑ i, w i*((p i+q i-x i)^2-(p i-x i)^2)/2) =
    ∑ i, w i*p i*q i := by
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem offset (a b c d : ℝ) :
    (a-c)*(b-c)+d - (a*b+d) = c^2-c*(a+b) := by ring

theorem frequency (e f w : ℝ) :
    w*(e+f)^2/2 + w*(e-f)^2/2 - w*e^2 = w*f^2 := by ring

theorem echo_sum {I : Type} [Fintype I] (e f w : I → ℝ) (m : ℝ) :
    (m+∑ i, w i*(e i+f i)^2/2)+(m+∑ i,w i*(e i-f i)^2/2)-
    2*(m+∑ i,w i*(e i)^2/2) = ∑ i,w i*(f i)^2 := by
  rw [mul_add, mul_sum]
  have h : (∑ i, w i*(e i+f i)^2/2)+(∑ i,w i*(e i-f i)^2/2)-
      (∑ i,2*(w i*(e i)^2/2)) = ∑ i,w i*(f i)^2 := by
    rw [← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    ring
  linarith

theorem ratio (a b u v k : ℝ) (ha : u=k*a) (hb : v=k*b)
    (hk : k≠0) (h : b≠0) : u/v=a/b := by
  rw [ha,hb]
  field_simp
  ring

theorem cut_gram (k d : ℝ) (h : 0<d) (p : 0≤k) : 0 ≤ k/d := div_nonneg p h.le

theorem translation (s a b x y m : ℝ) (h : x+y=0) :
    x*(a+s)+y*(b+s)+m=x*a+y*b+m := by
  linear_combination s*h
end Bridge
#print axioms Bridge.infinite_entry
#print axioms Bridge.vector_pair
#print axioms Bridge.offset
#print axioms Bridge.frequency
#print axioms Bridge.echo_sum
#print axioms Bridge.ratio
#print axioms Bridge.cut_gram
#print axioms Bridge.translation
