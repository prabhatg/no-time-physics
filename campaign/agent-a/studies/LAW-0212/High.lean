import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Filter Topology
namespace Hard
-- Free-energy normalized expansion, with r the scalar product of Gf with the residual.
noncomputable def total (a b : ℝ) := b + (a^2-b^2)/2
theorem projected (x y a b g r z : ℝ)
    (skew : 2*g=y-x) (induced : z= y-((a+b)*g+r)) :
    z= y+(a+b)*(x-y)/2-r := by
  rw [induced]
  rw [show x = y - 2*g by linarith]
  ring

theorem transfer (x y g r z : ℕ → ℝ) (a b : ℝ)
    (hx : Tendsto x atTop (𝓝 a)) (hy : Tendsto y atTop (𝓝 b))
    (hr : Tendsto r atTop (𝓝 0))
    (skew : ∀ i, 2*g i=y i-x i)
    (induced : ∀ i, z i= y i-((a+b)*g i+r i)) :
    Tendsto z atTop (𝓝 (total a b)) := by
  have f : z = fun i => y i + (a+b)*(x i-y i)/2-r i :=
    funext (fun i => projected _ _ _ _ _ _ _ (skew i) (induced i))
  rw [f,show total a b=b+(a+b)*(a-b)/2-0 by unfold total; ring]
  exact (hy.add ((tendsto_const_nhds.mul (hx.sub hy)).div_const _)).sub hr

theorem noRescue (a b : ℝ) (strong : 2 < a^2) (pos : 0 ≤ b) (small : b ≤ 1) :
    1 < total a b := by
  unfold total
  nlinarith

theorem required (a b d : ℝ) (allowed : total a b - d ≤ 1) :
    total a b - 1 ≤ d := by linarith

theorem loss (z n : ℕ → ℝ) (a : ℝ) (bad : 1<a)
    (hz : Tendsto z atTop (𝓝 a)) (hn : Tendsto n atTop (𝓝 0))
    (c : ℝ) : ∀ᶠ i in atTop, 2*(1-z i) < c*n i := by
  have lhs : Tendsto (fun i => 2*(1-z i)) atTop (𝓝 (2*(1-a))) :=
    tendsto_const_nhds.mul (tendsto_const_nhds.sub hz)
  have h : Tendsto (fun i => c*n i - 2*(1-z i)) atTop (𝓝 (c*0-2*(1-a))) :=
    (tendsto_const_nhds.mul hn).sub lhs
  filter_upwards [h.eventually (lt_mem_nhds (show 0 < c*0-2*(1-a) by linarith))] with i hi
  exact sub_pos.mp hi

theorem chord (a b : ℝ) (pos : 0 ≤ b) (small : b ≤ a) (bound : a ≤ 2) :
    a^2/2 ≤ total a b := by
  unfold total
  nlinarith

-- Coefficients one step beyond first order and up.
theorem higher (a b : ℝ) (h : b ≤ a) (hb : 0 ≤ b) (n : ℕ) :
    0 ≤ ((n:ℝ)*a+b)*(a-b)^n/((n+1).factorial:ℝ) := by
  have ha := hb.trans h
  have hd := sub_nonneg.mpr h
  positivity

theorem trunc (a b : ℝ) (h : b ≤ a) (hb : 0 ≤ b) (N : ℕ) :
    total a b ≤ total a b +
      ∑ n ∈ Finset.range N, ((((n:ℝ)+2)*a+b)*(a-b)^(n+2)/((n+2+1).factorial:ℝ)) := by
  apply le_add_of_nonneg_right
  exact Finset.sum_nonneg fun i _ => by simpa using higher a b h hb (i+2)

-- Independent subtraction of sufficient strength is not ruled out by this test.
theorem freedom (a b : ℝ) : total a b - total a b < 1 := by linarith

#print axioms transfer
#print axioms noRescue
#print axioms loss
#print axioms trunc
end Hard
