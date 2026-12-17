import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Lift
open Filter Topology

-- A family of sufficiently close null points forces a non-chain.
theorem contradiction (a d q : ℝ) (depth defect : ℕ → ℝ)
    (dominates : ∀ n, 2*depth n*defect n ≤ q)
    (large : Tendsto depth atTop atTop)
    (outside : Tendsto defect atTop (𝓝 (a-d))) (good : d < a) : False := by
  have hp : 0 < a-d := sub_pos.mpr good
  have hm := large.eventually (eventually_gt_atTop (q/(a-d)))
  have he := outside.eventually (lt_mem_nhds (show (a-d)/2<a-d by linarith))
  have hn := large.eventually (eventually_gt_atTop 0)
  obtain ⟨n,h1,h2,h3⟩ := (hm.and (he.and hn)).exists
  have eq : (a-d)/2 < defect n := h2
  have e := (div_lt_iff₀ hp).mp h1
  nlinarith [dominates n]

-- Null-lift choices with 1<b<2. The transverse shear residue is u.
theorem gapCandidate (b u n : ℝ)
    (hb : 1≤b) (hu : 0 < u) (hs : u < 1)
    (floor : n*u ≤ b+2) (ceil : b+2 < (n+1)*u) :
    1 ≤ n*u-b ∧ n*u-b ≤ 2 ∧ 2 ≤ n := by
  constructor
  · linarith
  constructor
  · linarith
  by_contra! h
  nlinarith

theorem gapNearest (b u n m l : ℝ) (hs : u < 1)
    (hu : 0 < u) (hn : b+2 < (n+1)*u)
    (branch : 2≤l) (h : m*u-l*b ≤ 2) : m ≤ l*n := by
  apply le_of_mul_le_mul_right _ hu
  nlinarith [mul_lt_mul_of_pos_left hn (show 0<l by linarith)]

-- An unsaturated plane includes a nontrivial coset. A vector or its
-- complement in a closed fundamental parallelogram is in the triangle.
theorem triangle (a b x y : ℝ)
    (ha : a≤2) (hb : b≤2) :
    a*x+b*y ≤ 2 ∨ a*(1-x)+b*(1-y) ≤ 2 := by
  by_contra! h
  linarith

-- Reused from LAW-0216/records.
theorem exactNull (a b m : ℤ) :
    (a^2+b^2+m^2)^2 = (2*a*m)^2+(2*b*m)^2+(m^2-a^2-b^2)^2 := by ring

theorem defect (u v a b m : ℝ) :
    (1+u^2+v^2)*(a^2+b^2+m^2) -
    (2*u*(2*a*m)+2*v*(2*b*m)+(1-u^2-v^2)*(m^2-a^2-b^2)) =
    2*((m*u-a)^2+(m*v-b)^2) := by ring

#print axioms contradiction
#print axioms gapCandidate
#print axioms gapNearest
#print axioms triangle
end Lift
