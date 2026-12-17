import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
open Filter Topology
namespace PointProbe

-- d(Q)=Q D(Q).  Direction v has unit current overlap, scaled energy k(Q).
theorem divergence (d k : ℝ → ℝ) (hk : Tendsto k atTop (𝓝 0))
    (trial : ∀ r : ℝ, ∀ᶠ q in atTop, 2*r - r^2*k q ≤ d q) :
    Tendsto d atTop atTop := by
  apply tendsto_atTop.2
  intro b
  let r := (b+1)/2
  have h := (tendsto_const_nhds (x := r^2)).mul hk
  rw [mul_zero] at h
  filter_upwards [trial r, h.eventually (gt_mem_nhds zero_lt_one)] with q t u
  change r ^ 2 * k q < 1 at u
  unfold r at *
  linarith

-- Source j possibly momentum dependent. Needed decay for a bounded d.
theorem necessary (j k d : ℝ) (hk : 0 < k)
    (h : ∀ r : ℝ, 2*r*j - r^2*k ≤ d) :
    j^2 ≤ d*k := by
  have a := h (j/k)
  have e : 2*(j/k)*j - (j/k)^2*k = j^2/k := by
    field_simp
    ring
  rw [e] at a
  exact (div_le_iff₀ hk).mp a

-- lambda squared = mass-squared parameter m for unit soft charge
theorem bf (q m R : ℝ) (hq : 0 < q) (hm : 0 < m) (hr : 0 ≤ R) :
    1/(q*(m/(m+q*(m*R)))) = 1/q + R := by
  have pos : 0 < m+q*(m*R) := by positivity
  field_simp
  ring

-- Both diagonal kinetic functions can be nonzero.
theorem twoChannel (q : ℝ) (h : 0 < q) :
    1/(q*(1/(2*(q+1)) + 1/(2+q*(2/(q+2))))) = 1/q + 3/(q+4) := by
  have h1 : 0 < 2+q*(2/(q+2)) := by positivity
  have h2 : 0 < 1/(2*(q+1)) + 1/(2+q*(2/(q+2))) := by positivity
  field_simp
  ring

-- Positivity in the local dual representation, for a finite set indexed
-- by i with link coefficients s_i. d encodes one real component of D_i.
theorem links {ι : Type} [Fintype ι] (m : ℝ)
    (s d : ι → ℝ) (hs : ∀ i, 0 ≤ s i)
    (b : ℝ) (hb : (m + ∑ i, s i)*b = ∑ i, s i*d i) :
    m*b^2 ≤ (∑ i, s i*(d i)^2) - (m+∑ i, s i)*b^2 := by
  have h : 0 ≤ ∑ i, s i*(d i - b)^2 :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hs i) (sq_nonneg _)
  have e : ∀ i, s i*(d i - b)^2 = s i*(d i)^2 - s i*d i*(2*b) + s i*b^2 := by
    intro i
    ring
  simp only [e, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.sum_mul, ← hb] at h
  linarith

#print axioms divergence
#print axioms necessary
#print axioms bf
#print axioms twoChannel
#print axioms links
end PointProbe

namespace PointProbe
theorem reciprocalChord (x y z r : ℝ) (h₀ : 0 < x) (h₁ : x < y)
    (h₂ : y < z) (h : 0 < r) :
    (z-x)/(r+y) ≤ (z-y)/(r+x)+(y-x)/(r+z) := by
  have hy := lt_trans h₀ h₁
  have hz := lt_trans hy h₂
  have h3 : 0 < (z-y)*(y-x)*(z-x) := mul_pos
    (mul_pos (sub_pos.mpr h₂) (sub_pos.mpr h₁)) (sub_pos.mpr (lt_trans h₁ h₂))
  field_simp
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith
#print axioms reciprocalChord
end PointProbe
