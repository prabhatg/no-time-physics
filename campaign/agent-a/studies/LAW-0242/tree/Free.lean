import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Topology.Order.IntermediateValue

namespace OpenStar

theorem reserve (q g k e : ℝ) (hq : 107000000 < q)
    (hg : g ≤ 5000000) (hk : k ≤ 32000000000000)
    (he : -(10*g+k/1000000) ≤ e) :
    25000000 < q + e := by linarith

theorem cross (top : ℝ → ℝ) (a b : ℝ) (hab : a ≤ b)
    (hc : ContinuousOn top (Set.Icc a b)) (hp : 0 < top a)
    (hm : top b < 0) : ∃ x ∈ Set.Icc a b, top x = 0 :=
  intermediate_value_Icc' hab hc ⟨hm.le,hp.le⟩

-- Difference of cross-multiplied angular-normalized energies.
theorem monotone (l m u v w z : ℝ) (h1 : 0 < l) (h2 : l ≤ m)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w) :
    (u + m*v + (m+1)*w - m*(m+1)*z) * (l*(l+1)) ≤
    (u + l*v + (l+1)*w - l*(l+1)*z) * (m*(m+1)) := by
  have hm : 0 < m := lt_of_lt_of_le h1 h2
  have aux : 0 ≤ (m-l)*((l+m+1)*u+l*m*v+(l+1)*(m+1)*w) := by
    exact mul_nonneg (sub_nonneg.mpr h2)
      (add_nonneg (add_nonneg (mul_nonneg (by linarith) hu)
      (mul_nonneg (mul_nonneg h1.le hm.le) hv))
      (mul_nonneg (mul_nonneg (by linarith) (by linarith)) hw))
  linarith

theorem shell (a b c x y : ℝ) :
    a*(a*x^2-2*b*x*y+c*y^2)=(a*x-b*y)^2+(a*c-b^2)*y^2 := by ring

theorem unstable (a b c : ℝ) (ha : 0 < a) (hd : a*c-b^2 < 0) :
    a*b^2-2*b*b*a+c*a^2 < 0 := by
  linarith [mul_neg_of_pos_of_neg ha hd]

#print axioms reserve
#print axioms cross
#print axioms monotone
#print axioms shell
#print axioms unstable
end OpenStar
