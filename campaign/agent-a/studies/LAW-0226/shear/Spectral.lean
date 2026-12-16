import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset
noncomputable section
namespace Spectral

def first (s : ℝ) := 3/((s+1)*(4*s+1))
def third (s : ℝ) := 3/((16*s+1)*(4*s+1))

theorem mediator (s q w : ℝ) (a : 0 < s) (b : 0 < q) (c : 0 ≤ w) :
    0 ≤ -(4*w*q)/(4*q+s)+4*w*q/(q+s) := by
  rw [show -(4*w*q)/(4*q+s)+4*w*q/(q+s) =
      12*w*q^2/((4*q+s)*(q+s)) by field_simp; ring]
  positivity

theorem tangent (s : ℝ) (p : 0 ≤ s) :
    1421*first s-180 ≤ 7436*third s := by
  apply sub_nonneg.mp
  rw [show 7436*third s - (1421*first s-180) =
      45*(4*s-3)^2*(16*s+45)/((s+1)*(4*s+1)*(16*s+1)) by
        unfold third first
        field_simp
        ring]
  positivity

theorem positive_bath {ι : Type} (I : Finset ι) (w s : ι → ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hs : ∀ i ∈ I, 0 ≤ s i)
    (budget : ∑ i ∈ I, w i ≤ 1) :
    1421*(∑ i ∈ I, w i*first (s i))-180 ≤
    7436*(∑ i ∈ I, w i*third (s i)) := by
  have h : ∑ i ∈ I, (1421*(w i*first (s i))-180*w i) ≤
      ∑ i ∈ I, 7436*(w i*third (s i)) := by
    apply sum_le_sum
    intro i hi
    linarith [mul_le_mul_of_nonneg_left (tangent (s i) (hs i hi)) (hw i hi)]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← Finset.mul_sum] at h
  linarith

theorem incompatible (x y : ℝ) (a : 439/1000 ≤ x)
    (b : y ≤ 51/1000) (p : 1421*x-180 ≤ 7436*y) : False := by linarith
#print axioms mediator
#print axioms tangent
#print axioms positive_bath
#print axioms incompatible
end Spectral
