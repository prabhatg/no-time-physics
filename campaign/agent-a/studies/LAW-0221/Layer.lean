import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Real Finset MeasureTheory
namespace Layer
-- Four powers of ordered volume offset the cubic inverse-rate cost.
theorem factorialBound (j : ℕ) :
    ((j+1).factorial : ℝ)^3 * j.factorial ≤ 8^j * (4*j).factorial := by
  induction j with
  | zero => norm_num
  | succ j ih =>
    have q : (j:ℝ)+2 ≤ 2*((j:ℝ)+1) := by linarith
    have c := pow_le_pow_left₀ (by positivity) q 3
    have step : ((j:ℝ)+2)^3*(j+1) ≤
        8*(4*j+4)*(4*j+3)*(4*j+2)*(4*j+1) := by
      calc
        _ ≤ (2*((j:ℝ)+1))^3*(j+1) := by gcongr
        _ = 8*((j:ℝ)+1)*(j+1)*(j+1)*(j+1) := by ring
        _ ≤ _ := by gcongr <;> linarith
    have a := mul_le_mul step ih (by positivity) (by positivity)
    rw [show 4*(j+1)=4*j+4 by omega, Nat.factorial_succ (4*j+3),
      Nat.factorial_succ (4*j+2),Nat.factorial_succ (4*j+1),Nat.factorial_succ (4*j),
      Nat.factorial_succ (j+1),Nat.factorial_succ j, pow_succ (8:ℝ)]
    push_cast
    rw [Nat.factorial_succ j] at a
    push_cast at a
    convert a using 1 <;> ring

theorem major (j : ℕ) (D : ℝ) (hD : 0 ≤ D) :
    2^(j+1)*(D^j*((j+1).factorial : ℝ)^3/(4*j).factorial) ≤
      2*((16*D)^j/j.factorial) := by
  have q := mul_le_mul_of_nonneg_left (factorialBound j)
    (show (0:ℝ) ≤ 2*2^j*D^j by positivity)
  rw [show 16*D=(2:ℝ)*8*D by ring, mul_pow, mul_pow]
  rw [← mul_div_assoc, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  convert q using 1 <;> ring

-- A deterministic square bound, with no stochastic independence hypothesis.
theorem dyadic (a : ℕ → ℝ) (k n : ℕ) :
    (∑ i ∈ range n, a (k+i))^2 ≤ ∑ i ∈ range n, 2^(i+1) * (a (k+i))^2 := by
  induction n generalizing k with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ',sum_range_succ']
    have d : (∑ i ∈ range n, (2:ℝ)^(i+1+1)*a (k+(i+1))^2) =
        2*(∑ i ∈ range n, (2:ℝ)^(i+1)*a (k+1+i)^2) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro i _
      rw [pow_succ' (2:ℝ) (i+1), show k+(i+1)=k+1+i by omega, mul_assoc]
    rw [d]
    have e : (∑ i ∈ range n, a (k+(i+1))) = ∑ i ∈ range n, a (k+1+i) :=
      sum_congr rfl (fun i _ => by rw [show k+(i+1)=k+1+i by omega])
    rw [e]
    simp only [add_zero, zero_add, pow_one]
    nlinarith [ih (k+1), sq_nonneg ((∑ i ∈ range n, a (k+1+i))-a k)]

variable {Ω : Type*} [MeasurableSpace Ω]
theorem noise (μ : Measure Ω) (a : ℕ → Ω → ℝ) (n : ℕ) (B D : ℝ)
    (hB : 0≤B) (hD : 0≤D)
    (i : ∀ j, Integrable (fun x => (a j x)^2) μ)
    (s : Integrable (fun x => (∑ j ∈ range n, a j x)^2) μ)
    (bd : ∀ j, (∫ x, (a j x)^2 ∂μ) ≤ B*(D^j*((j+1).factorial : ℝ)^3/(4*j).factorial)) :
    (∫ x, (∑ j ∈ range n, a j x)^2 ∂μ) ≤ 2*B*exp (16*D) := by
  have v : ∀ j ∈ range n, Integrable (fun x => 2^(j+1)*(a j x)^2) μ :=
    fun j _ => (i j).const_mul _
  have l := NormedSpace.expSeries_div_hasSum_exp ℝ (16*D)
  rw [← Real.exp_eq_exp_ℝ] at l
  calc
    _ ≤ ∫ x, ∑ j ∈ range n, 2^(j+1)*(a j x)^2 ∂μ := by
      apply integral_mono s (integrable_finset_sum _ v)
      intro x
      simpa only [zero_add] using dyadic (fun j => a j x) 0 n
    _ ≤ 2*B*∑ j ∈ range n, (16*D)^j/j.factorial := by
      rw [integral_finset_sum _ v, mul_sum]
      apply sum_le_sum
      intro j _
      rw [integral_const_mul]
      have p := mul_le_mul_of_nonneg_left (bd j) (show (0:ℝ)≤2^(j+1) by positivity)
      exact p.trans (by convert mul_le_mul_of_nonneg_left (major j D hD) hB using 1 <;> ring)
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      rw [← l.tsum_eq]
      exact Summable.sum_le_tsum (range n) (fun j _ => by positivity) l.summable

#print axioms factorialBound
#print axioms major
#print axioms dyadic
#print axioms noise
end Layer
