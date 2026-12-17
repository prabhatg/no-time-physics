import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Cost

-- x=s/r^2 ≥ 1/2 on support. a^3=h/r.
theorem oct (x a C P : ℝ) (hx : 1/2 ≤ x) (ha : 0≤a)
    (hc : 1≤C) (one : P ≤ 1) (pair : P ≤ C*x*a^6) :
    P ≤ 2*C*x*a^4 := by
  have cp : 0 ≤ C := by linarith
  have xp : 0 ≤ x := by linarith
  by_cases sm : a ≤ 1
  · have u : a^6 ≤ a^4 := by
      rw [show 6=4+2 by rfl, pow_add]
      exact mul_le_of_le_one_right (by positivity) (by nlinarith)
    nlinarith [mul_le_mul_of_nonneg_left u (show 0≤C*x by positivity),
      show 0≤C*x*a^4 by positivity]
  · have q : 1≤a^4 := one_le_pow₀ (le_of_not_ge sm)
    have h : 1≤2*C*x := by nlinarith
    exact one.trans (one_le_mul_of_one_le_of_one_le h q)

theorem geometric (n : ℕ) :
    ∑ j ∈ Finset.range n, (1/2:ℝ)^j = 2-2*(1/2:ℝ)^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih, pow_succ];ring

-- p is active probability divided by s², v the absolute bin second moment.
theorem trade (I : Finset ℕ) (p v : ℕ → ℝ) (c : ℝ)
    (h : ∀ i ∈ I, 0 < p i)
    (cost : ∀ i ∈ I, c^2 ≤ p i*v i) :
    (I.card*c)^2 ≤ (∑ i ∈ I, p i)*(∑ i ∈ I, v i) := by
  by_cases e : I = ∅
  · simp [e]
  let P := ∑ i ∈ I, p i
  let m := (I.card:ℝ)*c
  have hp : 0 < P := Finset.sum_pos h (Finset.nonempty_iff_ne_empty.mpr e)
  have q : ∀ i ∈ I, 2*m*P*c ≤ m^2*p i + P^2*v i := by
    intro i hi
    apply le_of_mul_le_mul_left _ (h i hi)
    nlinarith [sq_nonneg (m*p i-P*c),mul_le_mul_of_nonneg_left (cost i hi) (sq_nonneg P)]
  have t := Finset.sum_le_sum q
  rw [Finset.sum_const, nsmul_eq_mul, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← Finset.mul_sum] at t
  change m^2 ≤ P * _
  apply le_of_mul_le_mul_left _ hp
  change (I.card:ℝ)*(2*m*P*c) ≤ m^2*P + P^2*_ at t
  unfold m at *
  linarith

-- Pair Jacobian under A = 2 r²/(ac) and retention h=r.
theorem jac (a c r f : ℝ) (_ha : 0<a) (_hc : 0<c) (hr : 0<r) :
    f*r^2/r^2 * (a*c)/(4*r) = f/r*(a*c)/4 := by
  field_simp; left; ring

-- n retained paths, total squared count controlled by expected partners per path.
theorem occupancy (n e p K : ℝ) (hn : 0<n) (hk : 0<K)
    (hp : 0≤p) (cs : n^2 ≤ p*e) (bound : e≤K*n) : n/K ≤ p := by
  rw [div_le_iff₀ hk]
  apply le_of_mul_le_mul_left _ hn
  nlinarith [mul_le_mul_of_nonneg_left bound hp]
#print axioms trade
#print axioms oct
#print axioms occupancy
end Cost
