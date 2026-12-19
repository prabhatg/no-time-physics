import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
open Finset
namespace Flags

theorem ten (z : ℝ) (h : z = 1 - 8/9 - 32/45 + 32/55) : z = -1/55 := by
  rw [h];norm_num
theorem impossible (z : ℝ) (h : z = 1 - 8/9 - 32/45 + 32/55) (nonneg : 0 ≤ z) : False := by
  linarith [ten z h]

theorem variance {ι : Type} [Fintype ι] (p x : ι → ℝ) (hp : ∀ i,0≤p i)
    (norm : ∑ i,p i=1) : (∑ i,p i*x i)^2 ≤ ∑ i,p i*(x i)^2 := by
  let y := ∑ i,p i*x i
  have h : 0 ≤ ∑ i,p i*(x i-y)^2 := sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  have f (i : ι) : p i*(x i-y)^2=p i*x i^2-2*y*(p i*x i)+y^2*p i := by ring
  simp_rw [f,sum_add_distrib,sum_sub_distrib,← mul_sum,norm] at h
  unfold y at h
  nlinarith only [h]

-- For r lower and 12 upper events, t = 1/12. i,j count selected siblings.
noncomputable def prob (r i j : ℝ) : ℝ :=
  (1+3*r)/(1+3*r+i*r/4+3*j+i*j*(3*r/4))

theorem bounds (r : ℝ) (h : 100≤r) :
    191/100 ≤ prob r 1 0+prob r 0 1 ∧
    prob r 1 1 ≤ 3/4 ∧ prob r 2 0 ≤ 86/100 ∧ prob r 0 2 ≤ 1 := by
  have u : 92/100 ≤ prob r 1 0 := by
    unfold prob;rw [le_div_iff₀ (by linarith)];linarith
  have v : 99/100 ≤ prob r 0 1 := by
    unfold prob;rw [le_div_iff₀ (by linarith)];linarith
  exact ⟨by linarith,by unfold prob;rw [div_le_iff₀ (by linarith)];linarith,
    by unfold prob;rw [div_le_iff₀ (by linarith)];linarith,
    by unfold prob;rw [div_le_iff₀ (by linarith)];linarith⟩

-- A necessary condition from the first two moments of the fraction sum
-- U=(number of successful A and B flags)/q. The diagonal contribution
-- is bounded by 2a/q. The off-diagonal factor for each same class is ≤1.
def Moments (r a b : ℝ) : Prop :=
  ∀ q : ℕ, 0 < q →
    (a*(prob r 1 0+prob r 0 1))^2 ≤
      2*a/q+a*b*(prob r 2 0+2*prob r 1 1+prob r 0 2)

theorem jump (r a b : ℝ) (hr : 100≤r) (ha : 0<a) (hb : 0<b)
    (hm : Moments r a b) : 21/20*a ≤ b := by
  obtain ⟨q,hq⟩ := exists_nat_gt (20/a)
  have hq' : 0 < (q:ℝ) := lt_trans (by exact div_pos (by norm_num) ha) hq
  have hqn : 0 < q := Nat.cast_pos.mp hq'
  have hdiag : 2*a/q ≤ a^2/10 := by
    rw [div_le_iff₀ hq']
    rw [div_lt_iff₀ ha] at hq
    nlinarith only [mul_lt_mul_of_pos_left hq ha]
  obtain ⟨hl,hu,hv,hw⟩ := bounds r hr
  have h1 := mul_le_mul_of_nonneg_left hl ha.le
  have h2 := mul_le_mul_of_nonneg_left
    (show prob r 2 0 + 2*prob r 1 1 + prob r 0 2 ≤ 336/100 by linarith) (mul_pos ha hb).le
  have h3 := mul_self_le_mul_self (by positivity) h1
  apply le_of_mul_le_mul_left _ ha
  nlinarith only [hdiag,h2,h3,hm q hqn,sq_nonneg a]

theorem noSequence (a : ℕ → ℝ) (pos : ∀ i,0<a i) (cap : ∀ i,a i≤1)
    (law : ∀ i : ℕ,Moments (100+i) (a i) (a (i+1))) : False := by
  have growth (i : ℕ) : (1+i/20:ℝ)*a 0 ≤ a i := by
    induction i with
    | zero => simp
    | succ i ih =>
      have p := jump (100+i) _ _ (by simp) (pos i) (pos (i+1)) (law i)
      rw [Nat.cast_succ]
      nlinarith only [p,ih,mul_nonneg (Nat.cast_nonneg (α := ℝ) i) (pos 0).le]
  obtain ⟨i,h⟩ := exists_nat_gt (20/a 0)
  rw [div_lt_iff₀ (pos 0)] at h
  nlinarith only [growth i,cap i,h,pos 0]
end Flags
#print axioms Flags.ten
#print axioms Flags.impossible
#print axioms Flags.variance
#print axioms Flags.bounds
#print axioms Flags.jump
#print axioms Flags.noSequence
