import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
namespace Patch


theorem eliminate (a z w x y : ℝ) (h : a ≠ 0) :
    a*x^2 + 2*w*x*y + z*y^2 = a*(x+w/a*y)^2 + (z-w^2/a)*y^2 := by
  field_simp
  ring

theorem corner (g r h : ℝ) (hg : 1.984 ≤ g) (hr : r ≤ 1/64)
    (hn : 0 ≤ r) (m : g - 64*(r + r^2/2) ≤ h) : 0.976 < h := by
  nlinarith

theorem origin (h r k : ℝ) (hk : r*(1-r^2/6) ≤ k)
    (h0 : 0 < r) (hr : r ≤ 1/64) (m : k - 32*r^2 ≤ h) : 0.499*r < h := by
  have hr2 : r^2 ≤ (1/64:ℝ)^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hr2 h0.le]

theorem free (k w x : ℝ) (hw : 1-x ≤ w) (hw0 : 0 ≤ 1-x)
    (hk : k^2 ≥ 1-x^2) : k^2+w^2 ≥ 2*(1-x) := by nlinarith

-- Gap slopes on any sequence of momenta approaching zero.
open Filter Topology
theorem slope (h r : ℕ → ℝ) (pos : ∀ n, 0 < r n) (zero : Tendsto r atTop (𝓝 0))
    (lo : ∀ n, r n*(1-(r n)^2/6)-32*(r n)^2 ≤ h n)
    (hi : ∀ n, h n ≤ r n+32*(r n)^2) :
    Tendsto (fun n => h n / r n) atTop (𝓝 1) := by
  have a : Tendsto (fun n => 1 - (r n)^2/6 - 32*r n) atTop (𝓝 1) := by
    simpa using ((tendsto_const_nhds (x := (1:ℝ))).sub
      ((zero.pow 2).div_const 6)).sub ((tendsto_const_nhds (x := (32:ℝ))).mul zero)
  have b : Tendsto (fun n => 1+32*r n) atTop (𝓝 1) := by
    simpa using ((tendsto_const_nhds (x := (1:ℝ))).add
      ((tendsto_const_nhds (x := (32:ℝ))).mul zero))
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le a b
  · intro n
    rw [le_div_iff₀ (pos n)]
    linarith [lo n]
  · intro n
    rw [div_le_iff₀ (pos n)]
    convert hi n using 1
    ring

#print axioms slope
#print axioms eliminate
end Patch
