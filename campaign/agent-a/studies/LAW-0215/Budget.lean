import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory
open scoped BigOperators
namespace Budget
noncomputable section
variable {Ω : Type*} [MeasurableSpace Ω]

-- Pair measure at a typical point; no independence assumptions on the weights.
theorem gram (μ : Measure Ω) {ι : Type*} (s : Finset ι) (w : Ω → ℝ)
    (f : ι → Ω → ℝ) (K d : ℝ) (hk : 0<K) (hd : 0≤d)
    (iw : Integrable (fun x => w x ^ 2) μ)
    (ifw : ∀ i, Integrable (fun x => w x * f i x) μ)
    (iff' : ∀ i j, Integrable (fun x => f i x * f j x) μ)
    (demand : ∀ i ∈ s, d ≤ ∫ x, w x*f i x ∂μ)
    (row : ∀ i ∈ s, (∑ j ∈ s, ∫ x, f i x*f j x ∂μ) ≤ K) :
    s.card * d^2 ≤ K * ∫ x, (w x)^2 ∂μ := by
  let G := fun x => ∑ i ∈ s, f i x
  have ig : Integrable (fun x => w x*G x) μ := by
    simp only [G, Finset.mul_sum]
    exact integrable_finset_sum _ (fun i _ => ifw i)
  have jg : Integrable (fun x => G x ^ 2) μ := by
    simp only [G, pow_two, Finset.sum_mul, Finset.mul_sum]
    exact integrable_finset_sum _ (fun i _ => integrable_finset_sum _ (fun j _ => iff' j i))
  have low : s.card*d ≤ ∫ x, w x*G x ∂μ := by
    simp only [G, Finset.mul_sum]
    rw [integral_finset_sum _ (fun i _ => ifw i)]
    simpa using Finset.sum_le_sum demand
  have cap : (∫ x, G x ^ 2 ∂μ) ≤ s.card*K := by
    simp only [G, pow_two, Finset.sum_mul, Finset.mul_sum]
    rw [integral_finset_sum s (fun i _ => integrable_finset_sum s (fun j _ => iff' j i))]
    have h : ∀ i ∈ s, (∫ x, ∑ j ∈ s, f j x * f i x ∂μ) ≤ K := by
      intro i hi
      rw [integral_finset_sum s (fun j _ => iff' j i)]
      simp_rw [mul_comm (f _ _) (f i _)]
      exact row i hi
    simpa using Finset.sum_le_sum h
  have v := integral_mono (ig.const_mul (2*K*d))
    ((iw.const_mul (K^2)).add (jg.const_mul (d^2))) (fun x => by
      simp only [Pi.add_apply]
      nlinarith [sq_nonneg (K*w x-d*G x)])
  simp only [Pi.add_apply] at v
  rw [integral_const_mul,integral_add (iw.const_mul _) (jg.const_mul _),
      integral_const_mul, integral_const_mul] at v
  apply le_of_mul_le_mul_left _ hk
  linarith [mul_le_mul_of_nonneg_left low (show 0≤2*K*d by positivity),
    mul_le_mul_of_nonneg_left cap (sq_nonneg d)]

theorem ratio (q p : ℝ) (hp : 0<p) (hq : 0<q) :
    p^2*q^2/(p+q)^4 ≤ p^2/q^2 := by
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have h := pow_le_pow_left₀ hq.le (by linarith : q ≤ p+q) 4
  linarith [mul_le_mul_of_nonneg_left h (sq_nonneg p)]

-- One inverse squared-mass channel.
theorem bias (t q z : ℝ) (ht : 0<t) (hq : 0<q) (hz : 0<z) (hi : z ≤ 1) :
    t/(q+t) ≤ t/(q+t*z) ∧ t/(q+t*z) ≤ (t/(q+t))/z := by
  constructor
  · apply div_le_div_of_nonneg_left ht.le (by positivity)
    nlinarith
  · rw [le_div_iff₀ hz, div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_le_mul_of_nonneg_left hi (show 0 ≤ t*q by positivity)]
#print axioms gram
#print axioms ratio
#print axioms bias
end
end Budget

namespace Budget
open MeasureTheory
theorem sharp {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
    (w g : Ω → ℝ) (d c : ℝ) (hd : 0≤d) (hc : 0<c)
    (iw : Integrable (fun x => w x ^ 2) μ)
    (ig : Integrable (fun x => g x ^ 2) μ)
    (ic : Integrable (fun x => w x*g x) μ)
    (demand : d ≤ ∫ x, w x*g x ∂μ)
    (cap : (∫ x, g x ^ 2 ∂μ) ≤ c) :
    d^2 ≤ c * ∫ x, w x ^ 2 ∂μ := by
  have h := integral_mono (ic.const_mul (2*c*d))
    ((iw.const_mul (c^2)).add (ig.const_mul (d^2))) (fun x => by
      simp only [Pi.add_apply]
      nlinarith [sq_nonneg (c*w x-d*g x)])
  simp only [Pi.add_apply] at h
  rw [integral_const_mul,integral_add (iw.const_mul _) (ig.const_mul _),
      integral_const_mul, integral_const_mul] at h
  apply le_of_mul_le_mul_left _ hc
  linarith [mul_le_mul_of_nonneg_left demand (show 0≤2*c*d by positivity),
    mul_le_mul_of_nonneg_left cap (sq_nonneg d)]

theorem target (t q : ℝ) (ht : 0≤t) (hq : 0<q) :
    t^2-t^3/q ≤ q*t^2/(t+q) ∧ q*t^2/(t+q) ≤ t^2 := by
  constructor
  · rw [le_div_iff₀ (by positivity),sub_mul,div_mul_eq_mul_div,sub_le_iff_le_add,
       ← sub_le_iff_le_add',le_div_iff₀ hq]
    nlinarith [pow_nonneg ht 4]
  · rw [div_le_iff₀ (by positivity)]
    nlinarith [pow_nonneg ht 3]

theorem cutoff (T D δ b err : ℝ) (hD : 0<D) (hb : 0≤b)
    (hδ : b≤δ) (hl : δ≤D) (hT : 0≤T) (hu : T≤D)
    (he : |err| ≤ b) :
    |T - (1-(δ-b)/D)*(T-err)| ≤ δ := by
  have e : 0≤(δ-b)/D := div_nonneg (by linarith) hD.le
  have f : (δ-b)/D ≤ 1 := by rw [div_le_iff₀ hD]; linarith
  have g : (δ-b)/D*T ≤ δ-b := by
    rw [div_mul_eq_mul_div,div_le_iff₀ hD]
    nlinarith [mul_le_mul_of_nonneg_left hu (sub_nonneg.mpr hδ)]
  obtain ⟨p,r⟩ := abs_le.mp he
  rw [abs_le]
  constructor
  · nlinarith [mul_nonneg e hT, mul_le_mul_of_nonneg_left p (sub_nonneg.mpr f)]
  · nlinarith [mul_le_mul_of_nonneg_left r (sub_nonneg.mpr f)]
#print axioms sharp
#print axioms target
#print axioms cutoff
end Budget
