import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
noncomputable section
namespace Bound
def L (s : ℝ) := (1+s)*(1+4*s)*(1+16*s)*(1+64*s)
def C (s q : ℝ) := 1/(s+q)
def pair (s q : ℝ) := (4*q)^2*C s (4*q)-4*q^2*C s q
set_option maxHeartbeats 1000000 in
theorem four (s : ℝ) (h : 0≤s) :
   (-pair s (1/4)+332*pair s (1/16)-20176*pair s (1/64))/2835+C s (1/64)/64 = 1/L s := by
  unfold pair C L
  field_simp
  ring
theorem margin (b : ℝ) (h : 20≤b) : 15/b+85/b^2≤1 := by
  have hb : 0<b := by linarith
  rw [show 15/b+85/b^2=(15*b+85)/b^2 by field_simp; ring, div_le_iff₀ (by positivity)]
  nlinarith
theorem escape (q s : ℝ) (hq : 0<q) (hs : 0<s) :
  q^2/(s+q)-q= -(s*q/(s+q)) ∧ s*q/(s+q) < s := by
  constructor
  · field_simp; ring
  · rw [div_lt_iff₀ (by positivity)]; nlinarith [sq_pos_of_pos hs]
theorem budget {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω)
   (S K : Ω → ℝ) (h : ∀ x, 0≤S x)
   (ik : Integrable K μ) (i : Integrable (fun x => 1/L (S x)) μ)
   (e : ∀ x, K x ≤ 1/L (S x)) :
   (∫ x, K x ∂μ) ≤ ∫ x, (-pair (S x) (1/4)+332*pair (S x) (1/16)-
   20176*pair (S x) (1/64))/2835 + C (S x) (1/64)/64 ∂μ := by
  simp_rw [fun x => four (S x) (h x)]
  exact integral_mono ik i e
#print axioms four
#print axioms margin
#print axioms escape
#print axioms budget
end Bound
