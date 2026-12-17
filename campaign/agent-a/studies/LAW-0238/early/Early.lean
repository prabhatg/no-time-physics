import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Radiation

theorem closure (d : ℝ) (h : 2 * (1 + d) = 3 * (1 - d)) : 5*d=1 := by
  linarith

theorem asymptotic (normSq overlapSq : ℝ)
    (hn : 0 < normSq) (hb : 0 ≤ overlapSq) :
    0 < 2 * normSq + 3 * overlapSq ∧
    15 * (-(2:ℝ)/15 * normSq - overlapSq/5) = -(2 * normSq + 3 * overlapSq) ∧
    -(2:ℝ)/15 * normSq - overlapSq/5 < 0 := by
  refine ⟨by linarith, by ring, by linarith⟩

theorem sumSq (q₁ q₂ v₁ v₂ u₁ u₂ : ℝ) :
    (q₁^2 * v₁^2 + q₂^2 * v₂^2) * (u₁^2 + u₂^2) -
    (q₁*v₁*u₁ + q₂*v₂*u₂)^2 = (q₁*v₁*u₂-q₂*v₂*u₁)^2 := by ring

theorem projection (q₁ q₂ v₁ v₂ u₁ u₂ : ℝ)
    (hq : q₁^2 + q₂^2 ≤ 101/100)
    (hv₁ : v₁^2 ≤ 1/400) (hv₂ : v₂^2 ≤ 1/400)
    (hu : u₁^2 + u₂^2=1) :
    (q₁*v₁*u₁ + q₂*v₂*u₂)^2 ≤ 101/40000 := by
  have hs := sumSq q₁ q₂ v₁ v₂ u₁ u₂
  rw [hu, mul_one] at hs
  have h₁ := mul_le_mul_of_nonneg_left hv₁ (sq_nonneg q₁)
  have h₂ := mul_le_mul_of_nonneg_left hv₂ (sq_nonneg q₂)
  linarith only [hq,h₁,h₂,hs,sq_nonneg (q₁*v₁*u₂-q₂*v₂*u₁)]

theorem finiteBox (b t diagonal : ℝ) (ht : t^2 ≤ 101/40000)
    (hd : diagonal < -55/1000) :
    diagonal + 4*b*t - b^2/5 < -9/2000 := by
  nlinarith [sq_nonneg (b-10*t)]

#print axioms closure
#print axioms asymptotic
#print axioms sumSq
#print axioms projection
#print axioms finiteBox
end Radiation
