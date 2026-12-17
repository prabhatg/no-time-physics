import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Tide
variable {ι : Type}
theorem dilation (k second b : ℝ) (h : b = 4*k + second) :
    b / 2 = 2*k + second/2 := by linarith

theorem count (s : Finset ι) (b f : ι → ℝ) (limit B : ℝ)
    (hb : ∀ i ∈ s, 0 ≤ b i) (hf : ∀ i ∈ s, f i ≤ limit)
    (hs : ∑ i ∈ s, b i = B) : ∑ i ∈ s, b i * f i ≤ B * limit := by
  rw [← hs, Finset.sum_mul]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hf i hi) (hb i hi))

theorem peak (a b d : ℝ) : 4*a*b ≤ (a+b)^2 + 4*d^2 := by
  nlinarith [sq_nonneg (a-b), sq_nonneg d]

theorem onePort (a b : ℝ) (ha : 0 < a) (hb : 0 ≤ b) :
    b / (a+b) < 1 := by
  rw [div_lt_iff₀ (by linarith : 0 < a+b)]
  linarith

-- Normalize y by √B, z by 1/√B. z·y=1.
theorem normResidual (s : Finset ι) (y z : ι → ℝ)
    (hy : ∑ i ∈ s, (y i)^2 = 1) (h : ∑ i ∈ s, z i*y i = 1) :
    ∑ i ∈ s, (z i-y i)^2 = (∑ i ∈ s, (z i)^2)-1 := by
  simp only [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    mul_assoc, ← Finset.mul_sum, hy, h]
  ring

theorem residualCross (s : Finset ι) (y z f : ι → ℝ) (μ : ℝ)
    (hy : ∑ i ∈ s, (y i)^2 = 1) (h : ∑ i ∈ s, z i*y i = 1)
    (hm : ∑ i ∈ s, y i^2*f i = μ) :
    ∑ i ∈ s, (z i-y i)*(y i*(f i-μ)) =
      (∑ i ∈ s, z i*y i*f i)-μ := by
  have he (i : ι) : (z i-y i)*(y i*(f i-μ)) =
      (z i*y i*f i - y i^2*f i) - (z i*y i*μ-y i^2*μ) := by ring
  simp only [he, Finset.sum_sub_distrib, ← Finset.sum_mul, hy, h, hm]
  ring

theorem radar (s : Finset ι) (y z f : ι → ℝ) (μ : ℝ)
    (hy : ∑ i ∈ s, (y i)^2 = 1) (h : ∑ i ∈ s, z i*y i = 1)
    (hm : ∑ i ∈ s, y i^2*f i = μ) :
    ((∑ i ∈ s, z i*y i*f i)-μ)^2 ≤
    ((∑ i ∈ s, (z i)^2)-1) * ∑ i ∈ s, (y i*(f i-μ))^2 := by
  rw [← normResidual s y z hy h, ← residualCross s y z f μ hy h hm]
  exact Finset.sum_mul_sq_le_sq_mul_sq s (fun i => z i-y i) (fun i => y i*(f i-μ))

theorem conditioned (s : Finset ι) (d t : ι → ℝ) (r a : ℝ)
    (hn : ∑ i ∈ s, (d i)^2 = a) (ht : ∑ i ∈ s, d i*t i = r) :
    r^2 ≤ a * ∑ i ∈ s, (t i)^2 := by
  rw [← hn, ← ht]
  exact Finset.sum_mul_sq_le_sq_mul_sq s d t

theorem rod (g k b i : ℝ) (hg : g ≠ 0) (hb : b ≠ 0)
    (h : k = -(5/16 : ℝ)*(1+6*i/(b*g))) :
    (16*k+5)*b*g = -30*i := by rw [h]; field_simp; ring

theorem weakShift (v : ℝ) : 1-v^2 ≤ 2*(1-v) := by nlinarith [sq_nonneg (1-v)]

theorem loss (p n r a : ℝ) (hp : 0 ≤ p) (hn : 0 ≤ n)
    (ha : 0 ≤ a) (h : n*p ≤ r) :
    (n*p*(1-p)+(n*p)^2)*a ≤ (r+r^2)*a := by
  have hz := mul_nonneg hn hp
  apply mul_le_mul_of_nonneg_right _ ha
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ r+n*p by linarith),
    mul_nonneg hz hp]

theorem phaseRead (l s : ℝ) (hl : 0 < l) (hs : 0 ≤ s) :
    4*l*s/(l+s) ≤ 4*s := by
  rw [div_le_iff₀ (by linarith : 0 < l+s)]
  nlinarith [sq_nonneg s]

theorem poisson (u : ℝ) (hu : 0 ≤ u) :
    (u-1)^2 ≤ (u^2-1)^2 := by
  nlinarith [mul_nonneg (sq_nonneg (u-1)) (show 0 ≤ u^2+2*u by nlinarith)]

#print axioms dilation
#print axioms count
#print axioms peak
#print axioms onePort
#print axioms normResidual
#print axioms residualCross
#print axioms radar
#print axioms conditioned
#print axioms rod
#print axioms weakShift
#print axioms loss
#print axioms phaseRead
#print axioms poisson
end Tide
