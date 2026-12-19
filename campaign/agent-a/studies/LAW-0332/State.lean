import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Log.Basic
open scoped BigOperators
namespace State
variable {ι : Type} (F : Finset ι) (p : ι → ℝ)
theorem kms_units (K : ι → ℝ) (Z : ℝ) (i j : ι)
    (h : ∀ k,p k=Real.exp (-K k)/Z) :
    p i * Real.exp (K i-K j)=p j := by
  rw [h i,h j,div_mul_eq_mul_div,←Real.exp_add]
  congr 2
  ring
-- α_i(B)_ji=(p_j/p_i) B_ji. A and B may be arbitrary complex matrices.
theorem kms {𝕜 : Type} [Field 𝕜] (q : ι → 𝕜) (pos : ∀ i,q i ≠ 0)
    (A B : ι → ι → 𝕜) :
    (∑ i ∈ F, ∑ j ∈ F, q i*A i j*(q j/q i*B j i)) =
    (∑ j ∈ F, ∑ i ∈ F, q j*B j i*A i j) := by
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro i _
  have h := pos i
  field_simp
  ring
variable (b d t x y : ℝ)
theorem pair (h : b=1/d-1/2) : 1/d+1/2=b+1 := by rw [h];ring
theorem ratio (hb : 0<b) :
    Real.exp (-Real.log ((1+b)/b))=b/(1+b) := by
  rw [Real.exp_neg,Real.exp_log (by positivity : 0<(1+b)/b),inv_div]
theorem freq (hd : 0<d) (h2 : d<2) :
    Real.exp (Real.log ((2+d)/(2-d)))=(1/d+1/2)/(1/d-1/2) := by
  have u : 0<2-d := by linarith
  rw [Real.exp_log (by positivity : 0<(2+d)/(2-d))]
  field_simp
theorem occ (hb : 0<b) (h : Real.exp t=(1+b)/b) :
    b*(Real.exp t-1)=1 := by
  rw [h]
  field_simp
theorem central (hx : x>0) : (x^2-0^2)/(2*x)*2=x := by field_simp;ring
theorem radius (hy : y≠0) : x*y/y=x := by field_simp
theorem eta (hx : x>0) (h : x<y) : 1/(4*y)<1/(4*x) :=
  one_div_lt_one_div_of_lt (by positivity) (by linarith)
end State
#print axioms State.kms_units
#print axioms State.kms
#print axioms State.pair
#print axioms State.ratio
#print axioms State.freq
#print axioms State.occ
#print axioms State.central
#print axioms State.radius
#print axioms State.eta
