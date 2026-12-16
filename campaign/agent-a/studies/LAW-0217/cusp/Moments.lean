import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

open Real Filter MeasureTheory
namespace Moment
noncomputable section

theorem exponent (t u q : ℝ) :
    -(4*t + 2*u) + q*(t+u) = (t-u)*(q-4) + u*(2*q-6) := by ring

-- B_{ij} is the q-moment integral over one Siegel box.
theorem upper (B : ℕ × ℕ → ℝ) (q C : ℝ) (hq : q < 3)
    (hn : ∀ z, 0 ≤ B z)
    (cap : ∀ i j : ℕ, B (i,j) ≤
      C * exp (-(4*((i:ℝ)+j) + 2*j) + q*((i:ℝ)+j+j))) :
    Summable B := by
  have f := (hasSum_geometric_of_lt_one
    (exp_pos (q-4)).le (exp_lt_one_iff.mpr (show q-4<0 by linarith))).summable
  have g := (hasSum_geometric_of_lt_one
    (exp_pos (2*q-6)).le (exp_lt_one_iff.mpr (show 2*q-6<0 by linarith))).summable
  have h := (f.mul_of_nonneg g (fun i => pow_nonneg (exp_pos _).le i)
    (fun j => pow_nonneg (exp_pos _).le j)).mul_left C
  apply Summable.of_nonneg_of_le hn _ h
  rintro ⟨i,j⟩
  simp only [← exp_nat_mul, ← exp_add]
  simpa only [exponent, add_sub_cancel_right] using cap i j

theorem lower (b : ℕ → ℝ) (q c : ℝ) (hq : 3 ≤ q) (hc : 0<c)
    (lb : ∀ᶠ j : ℕ in atTop, c * exp ((j:ℝ)*(2*q-6)) ≤ b j) :
    ¬ Summable b := by
  intro hs
  have h : (∀ᶠ j : ℕ in atTop, c ≤ b j) := by
    filter_upwards [lb] with j hj
    exact le_trans (le_mul_of_one_le_right hc.le (one_le_exp_iff.mpr
      (mul_nonneg (Nat.cast_nonneg _) (by linarith)))) hj
  exact (not_le_of_gt hc) (le_of_tendsto_of_tendsto tendsto_const_nhds
    hs.tendsto_atTop_zero h)

-- A window with N ordered sites on one null line contributes to the sum
-- over receiver sites of the square of the preceding neighbor count.
theorem row (n : ℕ) : (∑ i ∈ Finset.range n, (i:ℝ)^2) =
    (n:ℝ)*((n:ℝ)-1)*(2*(n:ℝ)-1)/6 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,ih,Nat.cast_succ]
    ring

theorem rowCost (n : ℕ) (hn : 2 ≤ (n:ℝ)) :
    (n:ℝ)^3/8 ≤ ∑ i ∈ Finset.range n, (i:ℝ)^2 := by
  rw [row]
  have a := mul_le_mul (show (n:ℝ)/2 ≤ n-1 by linarith)
    (show (3:ℝ)*n/2 ≤ 2*n-1 by linarith)
    (show 0 ≤ (3:ℝ)*n/2 by positivity) (by linarith)
  linarith [mul_le_mul_of_nonneg_left a (Nat.cast_nonneg n)]

theorem separated (pair : ℤ) (distSq : ℝ) (h : pair ≠ 0)
    (hg : |2*(pair:ℝ)| ≤ distSq) : 2 ≤ distSq := by
  by_cases hp : pair > 0
  · have pa : 1 ≤ (pair:ℝ) := by exact_mod_cast (show 1 ≤ pair by omega)
    linarith [le_abs_self (2*(pair:ℝ))]
  · have pa : (pair:ℝ) ≤ -1 := by exact_mod_cast (show pair ≤ -1 by omega)
    linarith [neg_le_abs (2*(pair:ℝ))]

theorem average (R S c C : ℝ) (hr : 0<R) (hc : 0<c)
    (lowerBound : c*R^6*S ≤ C*R^8) : S ≤ C/c*R^2 := by
  apply le_of_mul_le_mul_left _ (show 0<c*R^6 by positivity)
  calc
    _ ≤ C*R^8 := lowerBound
    _ = _ := by field_simp; ring

theorem factor (a b : ℝ) :
    a^2*b^2*(1+a*b)=a^2*b^2+a^3*b^3 := by ring

#print axioms average
#print axioms upper
#print axioms lower
#print axioms rowCost
#print axioms separated
end
end Moment
