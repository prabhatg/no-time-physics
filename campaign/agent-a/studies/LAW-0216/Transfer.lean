import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Transfer
noncomputable section

-- f is the smooth invariant kernel, g is any shell test.
def mark (p b c m r y : ℝ) := 2*m^4*r^3*y/(p*b*c)

theorem density (p b c m r y : ℝ) (hp : 0<p) (hb : 0<b) (hc : 0<c)
    (hm : 0<m) (hr : 0<r) :
    p*b*(c/(m*r)^2)*mark p b c m r y = m*(2*(m*r)*y) := by
  unfold mark
  field_simp
  ring

theorem endpoint (p b f g : ℝ → ℝ) (m c T : ℝ) (hm : 0<m) (hc : 0<c)
    (ht : 0≤T) (hp : ∀ r : ℝ, 0<r → 0<p r) (hb : ∀ r : ℝ, 0<r → 0<b r) :
    (∫ r in (0:ℝ)..T, p r*b r*(c/(m*r)^2)*mark (p r) (b r) c m r (f (m*r))*g (m*r)) =
      ∫ s in (0:ℝ)..m*T, 2*s*f s*g s := by
  let F := fun s => 2*s*f s*g s
  calc
    _ = ∫ r in (0:ℝ)..T, m*F (m*r) := by
      rw [intervalIntegral.integral_of_le ht,intervalIntegral.integral_of_le ht]
      apply setIntegral_congr_fun measurableSet_Ioc
      intro r hr
      have h : 0<r := hr.1
      dsimp [F]
      rw [density _ _ _ _ _ _ (hp r h) (hb r h) hc hm h, mul_assoc m]
    _ = _ := by
      rw [intervalIntegral.integral_const_mul, ← smul_eq_mul,
          intervalIntegral.smul_integral_comp_mul_left, mul_zero]

-- A path uses a proper nonempty subset of a marked chain.
-- Independent internal signs are sampled on all but the last edge.
variable {ι : Type} [Fintype ι] [DecidableEq ι]
def flip (i : ι) (w : ι → Bool) (j : ι) := if j=i then !(w j) else w j
def bit (x : Bool) : ℝ := if x then -1 else 1
theorem vanish (s : Finset ι) (i : ι) (hi : i ∈ s) :
    (∑ w : ι → Bool, ∏ j ∈ s, bit (w j)) = 0 := by
  apply Finset.sum_involution (fun w _ => flip i w)
  · intro w _
    have e : (∏ j ∈ s.erase i, bit (flip i w j)) = ∏ j ∈ s.erase i, bit (w j) := by
      apply Finset.prod_congr rfl
      intro j hj
      simp [flip, (Finset.mem_erase.mp hj).1]
    rw [← Finset.prod_erase_mul s (fun j => bit (w j)) hi,
        ← Finset.prod_erase_mul s (fun j => bit (flip i w j)) hi,e]
    simp only [flip, if_true]
    cases w i <;> simp [bit]
  · intro w _ _ hw
    have h := congrFun hw i
    cases e : w i <;> simp [flip,e] at h
  · intro w _
    exact Finset.mem_univ _
  intro w _
  funext j
  by_cases h : j=i <;> simp [flip,h]

omit [Fintype ι] [DecidableEq ι] in
theorem square (s : Finset ι) (w : ι → Bool) :
    (∏ j ∈ s, bit (w j))^2=1 := by
  rw [← Finset.prod_pow]
  apply Finset.prod_eq_one
  intro j _
  cases w j <;> norm_num [bit]

theorem complement (s : Finset ι) (w : ι → Bool) :
    (∏ j ∈ s, bit (w j))*(∏ j, bit (w j)) =
      ∏ j ∈ Finset.univ \ s, bit (w j) := by
  conv_lhs => rhs; rw [← Finset.prod_sdiff (Finset.subset_univ s)]
  rw [← mul_assoc, mul_comm _ (∏ j ∈ Finset.univ \ s, bit (w j)),mul_assoc,
    ← sq,square,mul_one]
#print axioms endpoint
#print axioms vanish
#print axioms complement
end
end Transfer
