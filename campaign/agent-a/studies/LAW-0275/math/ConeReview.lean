import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace ConeReview
theorem iterate_floor (B r : ℝ) (hB : 0 < B) (hr : 1 ≤ r)
    (L : ℕ → ℝ) (hzero : L 0=B) (hstep : ∀ i, L (i+1)=B+r*L i)
    (i : ℕ) : ((i:ℝ)+1)*B ≤ L i := by
  induction i with
  | zero => simp [hzero]
  | succ n ih =>
    have h : 0 ≤ L n := le_trans (by positivity) ih
    rw [hstep, Nat.cast_succ]
    nlinarith [mul_le_mul_of_nonneg_right hr h]
theorem face (b x u k : ℝ) (hx : 0 ≤ x) (h : x<1)
    (hb : k<b) (hu : 4*k ≤ u) :
    k < (1-x)*b+x*u/4 := by
  nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hb),
    mul_le_mul_of_nonneg_left hu hx]
theorem evolution (x u b n : ℝ) (hn : n=(1-x)*b+x*u/4) :
    2*x*(n-u/4)*(u/4-b) = -2*x*(1-x)*(b-u/4)^2 := by
  rw [hn]
  ring
theorem weight (x v j : ℝ) (hx : x<1) (hv : 0<v) :
    v*(j+x-(j+1))<0 := by
  nlinarith
theorem tracking (x b n : ℝ) (hx : x<1) (h : n=(1-x)*b+x*n) :
    n=b := by
  have eq : (1-x)*(n-b)=0 := by linear_combination h
  exact sub_eq_zero.mp ((mul_eq_zero.mp eq).resolve_left (ne_of_gt (sub_pos.mpr hx)))
end ConeReview
#print axioms ConeReview.iterate_floor
#print axioms ConeReview.face
#print axioms ConeReview.evolution
#print axioms ConeReview.weight
#print axioms ConeReview.tracking
