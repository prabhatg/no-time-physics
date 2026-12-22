import Mathlib
open scoped BigOperators
namespace L403

-- h is the horizon rate, p = 2π. Equating the two temperatures.
theorem equal_temperature (g c h p : ℝ) (hp : p ≠ 0)
    (he : g / p = c*h / p) : g = c*h := by
  field_simp at he
  exact he

-- λ = b/c times an unknown efficiency η, D/d² = κ/period.
theorem cycle_scale (a c h p κ η : ℝ)
    (hc : 0 < c) (hh : 0 < h) (hp : 0 < p) (he : 0 < η)
    (ha : a*p*η = c*h*κ) : a = c*h/p ↔ κ = η := by
  have hn : c*h ≠ 0 := mul_ne_zero hc.ne' hh.ne'
  constructor
  · intro eq
    apply mul_left_cancel₀ hn
    rw [← ha, eq]
    field_simp
  · intro eq
    rw [eq] at ha
    exact (eq_div_iff hp.ne').mpr (mul_right_cancel₀ he.ne' ha)

theorem fixed_lambda (h Ω l : ℝ) (hl : 0 ≤ l)
    (hf : h^2 * Ω = l^2) : Real.sqrt (h^2 * Ω) = l := by
  rw [hf, Real.sqrt_sq hl]

theorem excess (a A b θ : ℝ) (h : θ^2 = a^2+A^2)
    (hb : b = θ-A) : a^2 = b^2+2*A*b := by
  rw [hb]
  linarith

-- Positive inputs with additive independent log-silences cannot have sqrt depth.
theorem union_obstruction (u v w : ℝ) (hu : 0 < u) (hv : 0 < v)
    (hw : w^2 = u^2+v^2) : Real.exp (-w) ≠ Real.exp (-u)*Real.exp (-v) := by
  rw [← Real.exp_add]
  intro he
  have e : w = u+v := by linarith [Real.exp_injective he]
  rw [e] at hw
  nlinarith [mul_pos hu hv]

-- Finite mixture, dimensionless exposure t and signal y.
theorem silence_bound {ι : Type} (s : Finset ι) (p t : ι → ℝ) (y : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1) :
    1 - ∑ i ∈ s, p i * Real.exp (-y*t i) ≤ y * ∑ i ∈ s, p i * t i := by
  rw [← hs, ← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have h : 1 - Real.exp (-y*t i) ≤ y*t i := by linarith [Real.add_one_le_exp (-y*t i)]
  nlinarith [mul_le_mul_of_nonneg_left h (hp i hi)]

theorem mean_cost (x m : ℝ) (hx : 0 < x) (hx1 : x ≤ 1)
    (h : 1 - Real.exp (-x) ≤ x^2*m) : 1 ≤ 2*x*m := by
  have h1 : 0 < 1+x := by linarith
  have h2 : Real.exp (-x) * (1+x) ≤ 1 := by
    rw [Real.exp_neg, inv_mul_le_iff₀ (Real.exp_pos x)]
    linarith [Real.add_one_le_exp x]
  have h3 : 0 ≤ 1 - Real.exp (-x) := sub_nonneg.mpr
    (Real.exp_le_one_iff.mpr (by linarith))
  apply le_of_mul_le_mul_left _ hx
  nlinarith [mul_nonneg h3 (sub_nonneg.mpr hx1)]

theorem probe (m U f : ℝ) (hm : 0 < m) (h : m*f = -m*U) : f = -U := by
  apply mul_left_cancel₀ hm.ne'
  rw [h]
  ring

theorem normalised (u z p : ℝ) (hu : 0 < u) (hz : 0 < z) :
    (u*p)/(u*z) = p/z := by field_simp <;> ring

#print axioms equal_temperature
#print axioms cycle_scale
#print axioms fixed_lambda
#print axioms excess
#print axioms union_obstruction
#print axioms silence_bound
#print axioms mean_cost
#print axioms probe
#print axioms normalised
end L403
