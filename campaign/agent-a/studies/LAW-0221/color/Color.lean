import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology MeasureTheory
namespace Color
noncomputable def S (x : ℝ) := if x = 0 then 1 else sin x / x

theorem sc : Continuous S := by
  apply continuous_iff_continuousAt.mpr
  intro x
  by_cases h : x = 0
  · subst x
    rw [← continuousWithinAt_compl_self]
    have t := (hasDerivAt_sin 0).tendsto_slope_zero
    simp only [zero_add,sin_zero,sub_zero,smul_eq_mul,cos_zero] at t
    unfold ContinuousWithinAt
    rw [show S 0 = 1 by simp [S]]
    apply t.congr'
    filter_upwards [self_mem_nhdsWithin] with x hx
    have e : x ≠ 0 := hx
    simp [S,e,div_eq_mul_inv,mul_comm]
  · have t := continuous_sin.continuousAt.div continuousAt_id h
    apply t.congr
    filter_upwards [eventually_ne_nhds h] with y hy
    simp [S,hy]

noncomputable def g (x : ℝ) := 1 - 2*cos x*S x + (S x)^2
noncomputable def F (x : ℝ) := x - sin x * S x

theorem gauge (x : ℝ) :
    cos x*(cos x - S x) + sin x*(sin x + (S x - cos x)*x⁻¹) = g x := by
  by_cases h : x = 0
  · subst x; norm_num [S,g]
  unfold g S
  rw [if_neg h]
  field_simp
  linarith [congrArg (fun a : ℝ => a*x^6) (sin_sq_add_cos_sq x)]

theorem positive (x : ℝ) : 0 ≤ g x := by
  unfold g
  nlinarith [sin_sq_add_cos_sq x, sq_nonneg (cos x - S x),sq_nonneg (sin x)]

theorem derivF (x : ℝ) (h : x ≠ 0) : HasDerivAt F (g x) x := by
  have hx : HasDerivAt S ((cos x * x - sin x * 1)/x^2) x := by
    apply ((hasDerivAt_sin x).div (hasDerivAt_id' x) h).congr_of_eventuallyEq
    filter_upwards [eventually_ne_nhds h] with y hy
    simp [S,hy]
  unfold F
  convert (hasDerivAt_id' x).sub ((hasDerivAt_sin x).mul hx) using 1
  unfold g S
  rw [if_neg h]
  field_simp
  ring

theorem cone (x : ℝ) (h : 0<x) :
    (∫ t in (0:ℝ)..x, g t)/x = 1 - (S x)^2 := by
  have c : Continuous F := continuous_id.sub (continuous_sin.mul sc)
  have d : Continuous g := by
    unfold g
    have := sc
    fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le h.le c.continuousOn
       (fun t ht => derivF t ht.1.ne') (d.intervalIntegrable 0 x)]
  simp only [F,S,if_neg h.ne',sin_zero,zero_mul,sub_zero]
  field_simp
  ring

theorem hc (x : ℝ) (h : 0 ≤ x) :
    x*cosh x ≤ (1 + x^2/3)*sinh x := by
  have mono (f g : ℝ → ℝ) (hfg : ∀ y, HasDerivAt f (g y) y)
      (hpos : ∀ y, 0 ≤ y → 0 ≤ g y) (z : ℝ) (hz : 0 ≤ z) : f 0 ≤ f z := by
    have m : MonotoneOn f (Set.Ici 0) := by
      apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
      · exact fun y _ => (hfg y).continuousAt.continuousWithinAt
      · exact fun y _ => (hfg y).differentiableAt.differentiableWithinAt
      · intro y hy
        have b := interior_subset hy
        rw [(hfg y).deriv]
        exact hpos y b
    exact m Set.left_mem_Ici hz hz
  have aux (z : ℝ) (hz : 0 ≤ z) : 0 ≤ z*cosh z - sinh z := by
    have d : ∀ y : ℝ, HasDerivAt (fun u => u*cosh u - sinh u) (y*sinh y) y := by
      intro y
      convert ((hasDerivAt_id' y).mul (hasDerivAt_cosh y)).sub (hasDerivAt_sinh y) using 1
      ring
    simpa using mono _ _ d (fun y hy => mul_nonneg hy (sinh_nonneg_iff.mpr hy)) z hz
  have d : ∀ y : ℝ, HasDerivAt (fun u => (1+u^2/3)*sinh u-u*cosh u)
      (y*(y*cosh y-sinh y)/3) y := by
    intro y
    have e := hasDerivAt_id' y
    convert ((((e.pow 2).div_const 3).const_add 1).mul (hasDerivAt_sinh y)).sub
      (e.mul (hasDerivAt_cosh y)) using 1
    ring
  have m := mono _ _ d (fun y hy => div_nonneg (mul_nonneg hy (aux y hy)) (by norm_num)) x h
  simp at m
  linarith

theorem exp2 (x : ℝ) (h : 0 ≤ x) : 1+x+x^2/2 ≤ exp x := by
  let f (y : ℝ) := exp y - (1+y+y^2/2)
  have d (y : ℝ) : HasDerivAt f (exp y -(1+y)) y := by
    have e := hasDerivAt_id' y
    convert (hasDerivAt_exp y).sub ((e.const_add 1).add ((e.pow 2).div_const 2)) using 1
    ring
  have m : MonotoneOn f (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · exact fun y _ => (d y).continuousAt.continuousWithinAt
    · exact fun y _ => (d y).differentiableAt.differentiableWithinAt
    · intro y _
      rw [(d y).deriv]
      linarith [add_one_le_exp y]
  have e := m Set.left_mem_Ici h h
  simp [f] at e
  linarith

theorem glower (x : ℝ) (h : 0 ≤ x) :
    1+2*x+4*x^2/3+8*x^3/15 ≤ 1+2*x*(∫ v in (0:ℝ)..1, exp (x*(1-v^2))) := by
  let g (v : ℝ) := 1+x*(1-v^2)+(x*(1-v^2))^2/2
  let F (v : ℝ) := v+x*(v-v^3/3)+x^2/2*(v-2*v^3/3+v^5/5)
  have d (v : ℝ) : HasDerivAt F (g v) v := by
    have e := hasDerivAt_id' v
    unfold F g
    convert (e.add ((e.sub ((e.pow 3).div_const 3)).const_mul x)).add
      (((e.sub (((e.pow 3).const_mul 2).div_const 3)).add ((e.pow 5).div_const 5)).const_mul (x^2/2)) using 1
    ring
  have gc : Continuous g := by unfold g; fun_prop
  have m := intervalIntegral.integral_mono_on (μ := volume) (show (0:ℝ)≤1 by norm_num)
    (gc.intervalIntegrable 0 1)
    (Continuous.intervalIntegrable (show Continuous (fun v : ℝ => exp (x*(1-v^2))) by fun_prop) 0 1)
    (fun v hv => exp2 _ (mul_nonneg h (by nlinarith [hv.1,hv.2])))
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun y _ => d y) (gc.intervalIntegrable 0 1)] at m
  have a := mul_le_mul_of_nonneg_left m h
  unfold F at a
  linarith

theorem spectral (x : ℝ) (h : 0<x) :
    8*x^3/15 ≤ 1+2*x*(∫ v in (0:ℝ)..1, exp (x*(1-v^2))) -
      2*x*(1+cosh (2*x)/sinh (2*x)) := by
  have s : 0 < sinh (2*x) := sinh_pos_iff.mpr (by positivity)
  have p : 2*x*(cosh (2*x)/sinh (2*x)) ≤ 1+(2*x)^2/3 := by
    rw [←mul_div_assoc,div_le_iff₀ s]
    exact hc _ (by positivity)
  linarith [glower x h.le]
#print axioms sc
#print axioms cone
#print axioms gauge
#print axioms positive
#print axioms hc
#print axioms exp2
#print axioms glower
#print axioms spectral
end Color
