import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.Convex.Deriv
open Real MeasureTheory Set
namespace Matter
-- Affine reciprocal primitive from LAW-0222 Cone.affine.
theorem affine (a : ℝ) (h : -1<a) :
    (∫ t in (0:ℝ)..1, 6*t*(1-t)/(1+a*t)^4) = 1/(1+a)^2 := by
  let F := fun t : ℝ => (3*t^2-(2-a)*t^3)/(1+a*t)^3
  have p : 0<1+a := by linarith
  have q (t : ℝ) (ht : t ∈ Set.uIcc (0:ℝ) 1) : 0<1+a*t := by
    rw [Set.uIcc_of_le zero_le_one] at ht
    by_cases e : t=0
    · simp [e]
    nlinarith [ht.2,mul_pos (lt_of_le_of_ne ht.1 (Ne.symm e)) p]
  have e : (∫ t in (0:ℝ)..1, 6*t*(1-t)/(1+a*t)^4) = F 1-F 0 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro t ht
      have k := q t ht
      have g := hasDerivAt_id' t
      convert ((((g.pow 2).const_mul 3).sub ((g.pow 3).const_mul (2-a))).div
        (((g.const_mul a).const_add 1).pow 3) (by positivity)) using 1
      field_simp
      ring
    · apply ContinuousOn.intervalIntegrable
      intro t ht
      exact ((continuousWithinAt_const.mul continuousWithinAt_id).mul
        (continuousWithinAt_const.sub continuousWithinAt_id)).div
        ((continuousWithinAt_const.add (continuousWithinAt_const.mul continuousWithinAt_id)).pow 4)
        (pow_ne_zero _ (q t ht).ne')
  rw [e]
  simp only [F,one_pow, mul_one,zero_pow (by decide : 2 ≠ 0),zero_pow (by decide : 3 ≠ 0),mul_zero,sub_zero,zero_div]
  field_simp
  ring

noncomputable def W (b : ℝ → ℝ) := ∫ t in (0:ℝ)..1, 6*t*(1-t)/b t^4
-- The reciprocal b=1/a is normalized to b(0)=1.
theorem chord (b : ℝ → ℝ) (hz : b 0=1)
    (d : DifferentiableOn ℝ b (Icc 0 1)) (e : DifferentiableOn ℝ (deriv b) (Icc 0 1))
    (f : ∀ t ∈ Icc (0:ℝ) 1, 0 ≤ (deriv^[2] b) t) :
    ∀ t ∈ Icc (0:ℝ) 1, b t ≤ 1+(b 1-1)*t := by
  intro t ht
  have q := convexOn_of_deriv2_nonneg' (convex_Icc (0:ℝ) 1) d e f
  have v := q.2 (left_mem_Icc.mpr zero_le_one) (right_mem_Icc.mpr zero_le_one)
    (sub_nonneg.mpr ht.2) ht.1 (sub_add_cancel 1 t)
  simp only [smul_eq_mul, mul_zero, mul_one, zero_add, hz] at v
  linarith

theorem bound (b : ℝ → ℝ) (p : ∀ t ∈ Icc (0:ℝ) 1, 0 < b t)
    (c : ContinuousOn b (Icc 0 1)) (h : ∀ t ∈ Icc (0:ℝ) 1, b t ≤ 1+(b 1-1)*t) :
    1/(b 1)^2 ≤ W b ∧
    ((∃ t ∈ Ioo (0:ℝ) 1, b t < 1+(b 1-1)*t) → 1/(b 1)^2 < W b) := by
  have a := affine (b 1-1) (by linarith [p 1 (right_mem_Icc.mpr zero_le_one)])
  rw [show 1+(b 1-1)=b 1 by ring] at a
  unfold W
  rw [← a]
  have e : ContinuousOn (fun t : ℝ => 6*t*(1-t)/(1+(b 1-1)*t)^4) (Icc 0 1) := by
    refine ContinuousOn.div ?_ ?_ ?_
    · fun_prop
    · fun_prop
    · exact fun t ht => (pow_pos ((p t ht).trans_le (h t ht)) 4).ne'
  have g : ContinuousOn (fun t : ℝ => 6*t*(1-t)/(b t)^4) (Icc 0 1) := by
    refine ContinuousOn.div ?_ (c.pow 4) ?_
    · fun_prop
    · exact fun t ht => (pow_pos (p t ht) 4).ne'
  have r : ∀ t ∈ Icc (0:ℝ) 1, 6*t*(1-t)/(1+(b 1-1)*t)^4 ≤ 6*t*(1-t)/(b t)^4 :=
    fun t ht => div_le_div_of_nonneg_left
      (mul_nonneg (mul_nonneg (by norm_num) ht.1) (sub_nonneg.mpr ht.2))
      (pow_pos (p t ht) 4) (pow_le_pow_left₀ (p t ht).le (h t ht) 4)
  refine ⟨intervalIntegral.integral_mono_on zero_le_one
    (e.intervalIntegrable_of_Icc zero_le_one) (g.intervalIntegrable_of_Icc zero_le_one) r, ?_⟩
  rintro ⟨t,ht,q⟩
  have j : t ∈ Icc (0:ℝ) 1 := Ioo_subset_Icc_self ht
  apply intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    zero_lt_one e g (fun x hx => r x (Ioc_subset_Icc_self hx))
  refine ⟨t,j,div_lt_div_of_pos_left (mul_pos (mul_pos (by norm_num) ht.1)
    (sub_pos.mpr ht.2)) (pow_pos (p t j) 4) ?_⟩
  exact pow_lt_pow_left₀ q (p t j).le (by decide)

theorem paired (θ r : ℝ) :
    (r*(1-cos θ))^2 + (r*sin θ)^2 = 2*r^2*(1-cos θ) := by
  linear_combination r^2 * sin_sq_add_cos_sq θ

theorem circles (r : ℝ) :
    (∫ θ in (0:ℝ)..(2*π), ((r*(1-cos θ))^2 + (r*sin θ)^2)) = 4*π*r^2 := by
  simp_rw [paired]
  rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_sub
    (intervalIntegrable_const) (continuous_cos.intervalIntegrable _ _),
    intervalIntegral.integral_const, integral_cos, sin_two_pi, sin_zero]
  simp only [smul_eq_mul]
  ring

theorem gap (q d n m : ℝ) (hq : q ≠ 0) (pn : 0<n) (e : n<m) :
    d+q^2/(8*π^2*m^2)<d+q^2/(8*π^2*n^2) := by
  rw [add_lt_add_iff_left]
  have aux : 0 < 8*π^2 := by positivity
  exact div_lt_div_of_pos_left (sq_pos_of_ne_zero hq) (mul_pos aux (sq_pos_of_pos pn))
    (mul_lt_mul_of_pos_left (pow_lt_pow_left₀ e pn.le (show (2:ℕ) ≠ 0 by decide)) aux)

#print axioms affine
#print axioms chord
#print axioms bound
#print axioms paired
#print axioms circles
#print axioms gap

open Filter Topology
-- C and R represent normalized statistics divided by the same d².
theorem closure (C R : ℝ → ℝ) (P B F G M Q T : ℝ)
    (p : 0<P) (b : 0<B) (f : 0<F) (m : 0<M) (q : 0<Q)
    (c : Tendsto C (𝓝[>] 0) (𝓝 (8*P*G*B^2*(F+T)/525)))
    (r : Tendsto R (𝓝[>] 0) (𝓝 (Q*B^2*F/(12*M)))) :
    Tendsto (fun d => 175*C d/(32*P*R d)) (𝓝[>] 0) (𝓝 (G*M/Q*(1+T/F))) := by
  have h := ((c.const_mul 175).div (r.const_mul (32*P)) (by positivity))
  convert h using 2
  field_simp
  ring

-- Integrate the squared field in the first derivative approximation.
theorem variance (v b : ℝ) :
    (∫ t in (0:ℝ)..1, (b+v*t)^2) - (∫ t in (0:ℝ)..1, b+v*t)^2 = v^2/12 := by
  have p : (fun t : ℝ => (b+v*t)^2) = (fun t => b^2+2*b*v*t+v^2*t^2) := by
    funext t
    ring
  rw [p,intervalIntegral.integral_add,intervalIntegral.integral_add,
      intervalIntegral.integral_add,intervalIntegral.integral_const,
      intervalIntegral.integral_const,intervalIntegral.integral_const_mul,
      intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,integral_pow,integral_id]
  · simp only [smul_eq_mul]
    norm_num
    ring
  all_goals apply Continuous.intervalIntegrable
  all_goals fun_prop
#print axioms closure
#print axioms variance
end Matter

namespace Gauge
noncomputable def dia (s t x : ℝ) :=
  (1+s)^4+4*s*(1+s)^2*t^2+(4*s*(1+s)-2*s*x)*t^4
noncomputable def square (s t x : ℝ) :=
  (1+s)^4+4*s*(1+s)^2*t^2+2*s^2*x*t^4

-- Negative log of the determinant ratio increases with angular defect x.
theorem diamondSlope (t x y : ℝ) (h : 0<t) (k : x<y) :
    dia 1 t x * dia (1/3) t y < dia 1 t y * dia (1/3) t x := by
  have a : 0<(y-x)*t^4*(352/81 + 160/27*t^2 + 16/9*t^4) :=
    mul_pos (mul_pos (sub_pos.mpr k) (by positivity)) (by positivity)
  unfold dia
  linarith only [a]

theorem squareSlope (t x y : ℝ) (h : 0<t) (k : x<y) :
    square 1 t x * square (1/3) t y < square 1 t y * square (1/3) t x := by
  have a : 0<(y-x)*t^4*(224/81 + 32/27*t^2) :=
    mul_pos (mul_pos (sub_pos.mpr k) (by positivity)) (by positivity)
  unfold square
  linarith only [a]

theorem transitive {G : Type} [Group G] (a b c d e : G)
    (p : a*b=e) (q : c*d=e) : a*b*(c*d)⁻¹=1 := by
  rw [p,q,mul_inv_cancel]
#print axioms diamondSlope
#print axioms squareSlope
#print axioms transitive
end Gauge

namespace Gauge
theorem equalized (r : ℝ) (p : 1<r) :
    let f := 1/(r*(r+1))
    let b := r^2/(r+1)
    2*(f/(1+f)^4-b/(1+b)^4)=2*(b^2/(1+b)^4-f^2/(1+f)^4) ∧
    2*(f/(1+f)^4-b/(1+b)^4)=2*(r-1)*r^2*(r+1)^3/(r^2+r+1)^4 := by
  have h : 0<r := by linarith
  dsimp
  constructor <;> field_simp <;> ring

#print axioms equalized
end Gauge
