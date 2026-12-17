import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory Filter Topology Finset
namespace Budget

-- s_j = 2^(-j-1). Summing the packing estimate BEFORE integrating over heights.
noncomputable def bill (u : ℝ) (j : ℕ) :=
  if 2*(2:ℝ)^(j+1) ≤ u then (2:ℝ)^(j+1) else 0

theorem dyadic (u : ℝ) (hu : 0 ≤ u) (n : ℕ) :
    ∑ j ∈ range n, bill u j ≤ u ∧ ∑ j ∈ range n, bill u j ≤ 2^(n+1)-2 := by
  induction n with
  | zero => simp [hu]
  | succ n ih =>
    rw [sum_range_succ, pow_succ _ (n+1)]
    unfold bill at *
    split_ifs with h
    · constructor <;> linarith [ih.2]
    · constructor
      · exact (add_zero _).le.trans ih.1
      · linarith [ih.2, show (0:ℝ)≤2^(n+1) by positivity]

variable {Ω : Type*} [MeasurableSpace Ω]
theorem integrated (μ : Measure Ω) (u : Ω → ℝ) (hu : ∀ x, 0 ≤ u x)
    (hi : Integrable u μ) (p : ℕ → ℝ) (hp : 0 ≤ p)
    (hb : ∀ j, Integrable (fun x => bill (u x) j) μ)
    (pack : ∀ j, p j ≤ ∫ x, bill (u x) j ∂μ) :
    Summable p := by
  apply summable_of_sum_le (c:=∫ x, u x ∂μ) hp
  intro s
  let n := s.sup id + 1
  have sub : s ⊆ range n := by
    intro i h
    exact mem_range.mpr (Nat.lt_succ_of_le (le_sup (f:=id) h))
  calc
    _ ≤ ∑ j ∈ range n, p j := sum_le_sum_of_subset_of_nonneg sub (fun i _ _ => hp i)
    _ ≤ ∑ j ∈ range n, ∫ x, bill (u x) j ∂μ := sum_le_sum (fun i _ => pack i)
    _ ≤ _ := by
      rw [← integral_finset_sum _ (fun i _ => hb i)]
      exact integral_mono (integrable_finset_sum _ (fun i _ => hb i)) hi
        (fun x => (dyadic (u x) (hu x) n).1)

-- A square completion for arbitrary complex/signed transmission via its modulus.
theorem price (μ : Measure Ω) (x y : Ω → ℝ) (a b : ℝ)
    (ix : Integrable (fun t => x t ^ 2) μ)
    (iy : Integrable (fun t => y t ^ 2) μ)
    (im : Integrable (fun t => x t * y t) μ)
    (need : a ≤ ∫ t, x t*y t ∂μ) (ha : 0 ≤ a)
    (cost : (∫ t, y t ^ 2 ∂μ) ≤ b) (hb : 0 < b) :
    a^2 ≤ b * ∫ t, x t ^ 2 ∂μ := by
  have h := integral_mono (im.const_mul (2*b*a))
    ((ix.const_mul (b^2)).add (iy.const_mul (a^2)))
    (show ∀ t, 2*b*a*(x t*y t) ≤ b^2*x t^2+a^2*y t^2 from by
      intro t
      nlinarith [sq_nonneg (b*x t-a*y t)])
  simp only [Pi.add_apply] at h
  rw [integral_const_mul,integral_add (ix.const_mul _) (iy.const_mul _),
    integral_const_mul,integral_const_mul] at h
  apply le_of_mul_le_mul_left _ hb
  linarith [mul_le_mul_of_nonneg_left need (show 0≤2*b*a by positivity),
    mul_le_mul_of_nonneg_left cost (sq_nonneg a)]

theorem billSum (s : Finset ℕ) (p v : ℕ → ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (pay : ∀ i ∈ s, 1/64 ≤ p i*v i) :
    (s.card:ℝ)^2 ≤ 64*(∑ i ∈ s, p i)*(∑ i ∈ s, v i) := by
  by_cases e : s = ∅
  · simp [e]
  let P := ∑ i ∈ s, p i
  let m : ℝ := s.card
  have pos : 0 < P := sum_pos hp (Finset.nonempty_iff_ne_empty.mpr e)
  have q : ∀ i ∈ s, 2*m*P ≤ m^2*p i + 64*P^2*v i := by
    intro i hi
    apply le_of_mul_le_mul_left _ (hp i hi)
    nlinarith [sq_nonneg (m*p i-P), mul_le_mul_of_nonneg_left (pay i hi) (sq_nonneg P)]
  have t := sum_le_sum q
  rw [sum_const, nsmul_eq_mul, sum_add_distrib, ← mul_sum, ← mul_sum] at t
  change m^2 ≤ 64*P*_
  apply le_of_mul_le_mul_left _ pos
  change m*(2*m*P) ≤ m^2*P+64*P^2*_ at t
  linarith

-- Tail version. As tail budget b→0 the price per n² goes to infinity.
theorem fixed (n : ℕ) (p v : ℕ → ℝ)
    (hp : ∀ i, 0 < p i) (pay : ∀ i, 1/64 ≤ p i*v i) :
    (n:ℝ)^2 ≤ 64*(∑ i ∈ Ico n (2*n), p i)*(∑ i ∈ Ico n (2*n), v i) := by
  have t := billSum (Ico n (2*n)) p v (fun i _ => hp i) (fun i _ => pay i)
  simpa [Nat.card_Ico, show 2*n-n=n by omega] using t

#print axioms dyadic
#print axioms integrated
#print axioms price
#print axioms billSum
#print axioms fixed
end Budget
