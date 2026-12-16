import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory Filter Topology
namespace Band
-- Three independent null increments, cut on both squared chords.
theorem square (s : ℝ) :
    (∫ v in (1:ℝ)..2, 1/v * (s/2)^2 / 16) = s^2*log 2/64 := by
  rw [intervalIntegral.integral_div, intervalIntegral.integral_mul_const,
    integral_one_div_of_pos (by norm_num) (by norm_num), div_one]
  ring

-- A longitudinal shift changes the outer lift product by the opposite chord integer.
theorem residue (p n a b k : ℤ) (hp : Prime p) (hn : ¬ p ∣ n)
    (ha : p ∣ (k+a*n)-1) (hb : p ∣ (k+b*n)-1) : p ∣ a-b := by
  have h : p ∣ (a-b)*n := by
    convert dvd_sub ha hb using 1
    ring
  exact (hp.dvd_mul.mp h).resolve_right hn

theorem multiplier (p m l k H s : ℝ) (hp : 0<p) (hm : p≤m) (hl : 0≤l)
    (h : m*l ≤ k) (b : k ≤ 2*H*s) : l ≤ 2*H*s/p := by
  rw [le_div_iff₀ hp]; nlinarith

theorem powers :
    let H : ℤ := 96
    let P : ℤ := 80
    let L : ℤ := -5
    8*H-11*P = -112 ∧ 6*H-10*P = -224 ∧
    6*H-8*P+H-P+L = -53 ∧ 3*H-5*P = -112 := by decide

-- Generic ratio test after cancelling the common s^4.
theorem bill (a C u E : ℝ) (hc : 0<C) (hu : 0<u)
    (s : ℝ) (hs : 0<s) (paid : (a*s^2)^2 ≤ C*s^4*u*E) :
    a^2/(C*u) ≤ E := by
  apply (div_le_iff₀ (by positivity : 0<C*u)).mpr
  apply le_of_mul_le_mul_right _ (by positivity : 0<s^4)
  linarith

theorem impossible (a C E : ℝ) (ha : 0<a) (u : ℕ → ℝ)
    (hu : Tendsto u atTop (𝓝 0))
    (h : ∀ᶠ j in atTop, a^2 ≤ C*u j*E) : False := by
  have lim := (hu.const_mul C).mul_const E
  have d := ge_of_tendsto lim h
  nlinarith

-- Positive mass Yukawa multipliers.
theorem inc (f g : ℝ → ℝ) (x : ℝ) (hx : 0 ≤ x)
    (h : ∀ t, HasDerivAt f (g t) t)
    (hg : ∀ t, 0 ≤ t → 0 ≤ g t) : f 0 ≤ f x := by
  have m : MonotoneOn f (Set.Icc 0 x) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc 0 x)
    · exact fun t _ => (h t).continuousAt.continuousWithinAt
    · exact fun t _ => (h t).differentiableAt.differentiableWithinAt
    · intro t ht
      rw [(h t).deriv]
      exact hg t (interior_subset ht).1
  exact m (Set.left_mem_Icc.mpr hx) (Set.right_mem_Icc.mpr hx) hx

theorem lower (x : ℝ) (hx : 0≤x) :
    1 - x^2/2 ≤ (1+x)*exp (-x) := by
  have v := inc (fun t => (1+t)*exp (-t) + t^2/2)
      (fun t => t*(1-exp (-t))) x hx (by
        intro t
        have a := hasDerivAt_id' t
        convert ((a.const_add 1).mul a.neg.exp).add ((a.pow 2).div_const 2) using 1
        ring) (by
          intro t ht
          exact mul_nonneg ht (sub_nonneg.mpr (exp_le_one_iff.mpr (by linarith))))
  norm_num at v
  linarith

theorem upper (x : ℝ) (hx : 0≤x) :
    (1+x)*exp (-x) ≤ 3/(1+x^2) := by
  have v := Real.sum_le_exp_of_nonneg hx 5
  norm_num [Finset.sum_range_succ, Nat.factorial] at v
  rw [exp_neg, ← div_eq_mul_inv, div_le_div_iff₀ (exp_pos _) (by positivity)]
  nlinarith [sq_nonneg (x*(x-2))]

-- Supporting tangent in squared-radius coordinates.
theorem tangent (x a : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ a) :
    (1+a-(x^2-a^2)/2)*exp (-a) ≤ (1+x)*exp (-x) := by
  let f := fun t : ℝ => (1+t)*exp (-t) + t^2/2*exp (-a)
  have h (t : ℝ) : HasDerivAt f (t*(exp (-a)-exp (-t))) t := by
    have u := hasDerivAt_id' t
    unfold f
    convert ((u.const_add 1).mul u.neg.exp).add
      (((u.pow 2).div_const 2).mul_const (exp (-a))) using 1
    ring
  have v : f a ≤ f x := by
    rcases le_total a x with ax | xa
    · have m : MonotoneOn f (Set.Icc a x) := by
        apply monotoneOn_of_deriv_nonneg (convex_Icc _ _)
        · exact fun t _ => (h t).continuousAt.continuousWithinAt
        · exact fun t _ => (h t).differentiableAt.differentiableWithinAt
        · intro t ht
          rw [(h t).deriv]
          have at' := (interior_subset ht).1
          exact mul_nonneg (ha.trans at') (sub_nonneg.mpr (exp_le_exp.mpr (neg_le_neg at')))
      exact m (Set.left_mem_Icc.mpr ax) (Set.right_mem_Icc.mpr ax) ax
    · have m : AntitoneOn f (Set.Icc x a) := by
        apply antitoneOn_of_deriv_nonpos (convex_Icc _ _)
        · exact fun t _ => (h t).continuousAt.continuousWithinAt
        · exact fun t _ => (h t).differentiableAt.differentiableWithinAt
        · intro t ht
          rw [(h t).deriv]
          have xt := (interior_subset ht).1
          have ta := (interior_subset ht).2
          exact mul_nonpos_of_nonneg_of_nonpos (hx.trans xt) (sub_nonpos.mpr (exp_le_exp.mpr (neg_le_neg ta)))
      exact m (Set.left_mem_Icc.mpr xa) (Set.right_mem_Icc.mpr xa) xa
  unfold f at v
  linarith

-- d is the packing radius, r the cap radius, r/d ≥ 4.
theorem cap (r d : ℝ) (hd : 0 ≤ d) (h : 4*d ≤ r) :
    (r+d)^2 ≤ 25/16*r^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 9*r+4*d by linarith)]

-- Charge of one path, summed over cumulative bins from the first containing it.
theorem cumulative (s : ℝ) :
    (3:ℝ)/4 * (∑' k : ℕ, (1/4:ℝ)^k * (1/s^2)) = 1/s^2 := by
  rw [tsum_mul_right, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  ring

#print axioms cumulative
#print axioms cap
#print axioms tangent
#print axioms square
#print axioms residue
#print axioms multiplier
#print axioms powers
#print axioms bill
#print axioms impossible
#print axioms lower
#print axioms upper
end Band
