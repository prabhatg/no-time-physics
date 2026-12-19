import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Gram
open Finset
-- One weighted coordinate of the translated Hamiltonian. A real even vacuum pairs j with r j.
theorem pair (x p q : ℝ) :
  ((x^2-(x-q)^2) + ((p+q-x)^2-(p-x)^2)) / 2 = p*q := by ring

theorem matrix {ι : Type} [Fintype ι] (r : ι ≃ ι) (x w : ι → ℝ) (p q : ℝ)
    (even : ∀ i, w (r i) = w i) (reflect : ∀ i, x (r i) = p+q-x i) :
    ∑ i, w i * (x i ^ 2 - (x i - q)^2)/2 = (∑ i, w i) * (p*q/2) := by
  let f := fun i => w i * (x i ^ 2 - (x i - q)^2)/2
  have h : (∑ i, f (r i)) = ∑ i, f i := Equiv.sum_comp r f
  have h2 : ∑ i, (f i + f (r i)) = ∑ i, w i * (p*q/2)*2 := by
    apply sum_congr rfl
    intro i _
    unfold f
    rw [even,reflect]
    ring
  rw [sum_add_distrib,h,← sum_mul,← sum_mul] at h2
  change ∑ i, f i = _
  linarith

theorem lower_upper (a b l k t : ℝ) (pos : 0 < b-l)
    (margin : k^2 ≤ (a-l)*(b-l)) :
    0 ≤ (a-l) - 2*k*t + (b-l)*t^2 := by
  apply nonneg_of_mul_nonneg_left _ pos
  nlinarith [sq_nonneg (k-(b-l)*t)]

theorem uniqueness (A B C D e f : ℝ) (h : A ≤ C) (k : B ≤ D)
    (p : A = D + e - f) (q : C = B + e - f) : A=C ∧ B=D := by
  constructor <;> linarith

theorem work (e p q : ℝ) :
  ((e+(p-q)+p)^2-(e+(p-q)+q)^2)/2-((e+p)^2-(e+q)^2)/2 = (p-q)^2 := by ring

theorem visibility (V L K a : ℝ) (pos : 0 < L) (v : V^2 ≤ 1)
    (comm : V^2 ≤ 4*a*(1-V^2)) (bound : a*L ≤ 2*K) :
    V^2 * (L + 8*K) ≤ 8*K := by
  nlinarith [mul_le_mul_of_nonneg_right comm pos.le,
    mul_le_mul_of_nonneg_right bound (sub_nonneg.mpr v)]

theorem phase_limit (D E u v : ℝ) (h : D=E) (h2 : D+u=E+v) : u=v := by linarith

theorem leakage (a b c s : ℝ) (h : a*b=c^2) :
    (a+2*s*c+s^2*b)*b=(c+s*b)^2 := by linear_combination h

theorem cost (p q m R : ℝ) :
    R/2*(p^2+q^2)+2*m*(p+q-1)^2 =
    (R/4)*(p-q)^2 + R/4*(p+q)^2 + 2*m*(p+q-1)^2 := by ring

theorem dilation (E t c d : ℝ) (h : c*d=1) : (c*E)*(d*t)=E*t := by
  linear_combination E*t*h

theorem bias (p q A B : ℝ) :
    (p*A-q*B)-(A-B) = (p-1)*A-(q-1)*B := by ring
end Gram
#print axioms Gram.pair
#print axioms Gram.matrix
#print axioms Gram.lower_upper
#print axioms Gram.uniqueness
#print axioms Gram.work
#print axioms Gram.visibility
#print axioms Gram.phase_limit
#print axioms Gram.leakage
#print axioms Gram.cost
#print axioms Gram.dilation
#print axioms Gram.bias
