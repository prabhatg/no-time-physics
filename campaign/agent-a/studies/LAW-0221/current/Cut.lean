import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology MeasureTheory
namespace Cut
noncomputable def rate (t x : ℝ) := (√(1-4*t/x))^3
noncomputable def S (t y : ℝ) := 4*t/(1-y^2)
theorem primitive (t y : ℝ) (ht : 0<t) (h : 0≤y) (hy : y<1) :
    rate t (S t y) / (S t y)^3 * (8*t*y/(1-y^2)^2) = (y^4-y^6)/(8*t^2) := by
  have n : 0 < 1-y^2 := by nlinarith
  have w : 1-4*t/S t y = y^2 := by unfold S; field_simp
  unfold rate
  rw [w, Real.sqrt_sq h]
  unfold S
  field_simp
  ring

theorem finite_sum (t b : ℝ) (ht : 0<t) (hb : 0≤b) (hl : b<1) :
    (∫ x in (4*t)..S t b, rate t x / x^3) =
      (b^5/5-b^7/7)/(8*t^2) := by
  have hh : ∀ y ∈ Set.uIcc 0 b, 0 ≤ y ∧ y < 1 := by
    rw [Set.uIcc_of_le hb]
    exact fun _ h => ⟨h.1,h.2.trans_lt hl⟩
  have pos : ∀ y ∈ Set.uIcc 0 b, 0 < 1-y^2 := by
    intro y hy
    obtain ⟨h,g⟩ := hh y hy
    nlinarith
  have d : ∀ y ∈ Set.uIcc 0 b, HasDerivAt (S t) (8*t*y/(1-y^2)^2) y := by
    intro y hy
    have a := (((hasDerivAt_id' y).pow 2).const_sub 1)
    unfold S
    convert (hasDerivAt_const y (4*t)).div a (pos y hy).ne' using 1
    ring
  have c : ContinuousOn (fun y => 8*t*y/(1-y^2)^2) (Set.uIcc 0 b) :=
    ContinuousOn.div (by fun_prop) (by fun_prop) (fun y hy => pow_ne_zero _ (pos y hy).ne')
  have k : ContinuousOn (fun x => rate t x / x^3) ((S t) '' Set.uIcc 0 b) := by
    have nz : ∀ x ∈ (S t) '' Set.uIcc 0 b, x ≠ 0 := by
      rintro _ ⟨y,hy,rfl⟩
      exact (div_pos (by positivity) (pos y hy)).ne'
    unfold rate
    exact ContinuousOn.div ((ContinuousOn.sub continuousOn_const
      (ContinuousOn.div continuousOn_const continuousOn_id nz)).sqrt.pow 3)
      (by fun_prop) (fun x hx => pow_ne_zero _ (nz x hx))
  have j := intervalIntegral.integral_comp_mul_deriv' d c k
  simp only [show S t 0 = 4*t by simp [S]] at j
  rw [← j]
  have u : ∀ y ∈ Set.uIcc 0 b, HasDerivAt (fun z => (z^5/5-z^7/7)/(8*t^2))
      ((y^4-y^6)/(8*t^2)) y := by
    intro y _
    have a := hasDerivAt_id' y
    convert (((a.pow 5).div_const 5).sub ((a.pow 7).div_const 7)).div_const (8*t^2) using 1
    ring
  have m := intervalIntegral.integral_eq_sub_of_hasDerivAt u
    (by apply Continuous.intervalIntegrable;fun_prop)
  simp only [Function.comp_apply]
  rw [intervalIntegral.integral_congr (g := fun y => (y^4-y^6)/(8*t^2))
    (fun y hy => primitive t y ht (hh y hy).1 (hh y hy).2),m]
  simp

theorem sum_rule (t : ℝ) (ht : 0<t) :
    Tendsto (fun R => ∫ x in (4*t)..R, rate t x / x^3)
       atTop (𝓝 (1/(140*t^2))) := by
  have z : Tendsto (fun x : ℝ => 4*t/x) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_id
  have w := Real.continuous_sqrt.continuousAt.tendsto.comp (z.const_sub 1)
  have w' : Tendsto (fun x : ℝ => √(1-4*t/x)) atTop (𝓝 1) := by
    simpa [Function.comp_def] using w
  have g := (((w'.pow 5).div_const 5).sub ((w'.pow 7).div_const 7)).div_const (8*t^2)
  rw [show ((1:ℝ)^5/5-1^7/7)/(8*t^2) = 1/(140*t^2) by ring] at g
  apply g.congr'
  filter_upwards [eventually_ge_atTop (4*t)] with R h
  have rp : 0<R := by linarith
  have lo : 0≤1-4*t/R := sub_nonneg.mpr ((div_le_one rp).mpr h)
  have hi : √(1-4*t/R)<1 := by
    rw [Real.sqrt_lt lo (by norm_num)]
    nlinarith [show 0 < 4*t/R by positivity]
  have id : S t (√(1-4*t/R)) = R := by
    unfold S
    rw [Real.sq_sqrt lo]
    field_simp
  have j := finite_sum t _ ht (Real.sqrt_nonneg _) hi
  rw [id] at j
  exact j.symm

theorem ward (t Q : ℝ) (I J : ℝ → ℝ)
    (h : ∀ x : ℝ, HasDerivAt I (-J x) x) (c : Continuous J) :
    2*I t-2*(∫ x in (0:ℝ)..1, I (t+x*(1-x)*Q)) =
      Q*(∫ x in (0:ℝ)..1, (1-2*x)^2*J (t+x*(1-x)*Q)) := by
  have k : Continuous I := continuous_iff_continuousAt.mpr fun x => (h x).continuousAt
  have d : ∀ x ∈ Set.uIcc (0:ℝ) 1, HasDerivAt
      (fun u => (1-2*u)*I (t+u*(1-u)*Q))
      ((-2)*I (t+x*(1-x)*Q)-Q*((1-2*x)^2*J (t+x*(1-x)*Q))) x := by
    intro x _
    have a := hasDerivAt_id' x
    have b := ((a.mul (a.const_sub 1)).mul_const Q).const_add t
    convert (((a.const_mul 2).const_sub 1).mul ((h _).comp x b)) using 1
    simp only [Function.comp_apply]
    ring
  have l := intervalIntegral.integral_eq_sub_of_hasDerivAt d
    (by apply Continuous.intervalIntegrable; fun_prop)
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
    (by apply Continuous.intervalIntegrable;fun_prop),intervalIntegral.integral_const_mul,
    intervalIntegral.integral_const_mul] at l
  norm_num at l
  linarith

theorem blind (t s : ℝ) (hs : 0<s) (h : s≤4*t) : rate t s = 0 := by
  have q := sub_nonpos.mpr ((one_le_div hs).mpr h)
  simp [rate,Real.sqrt_eq_zero_of_nonpos q]

theorem cut (v : ℝ) :
    3*(∫ x in ((1-v)/2)..((1+v)/2), (1-2*x)^2) = v^3 := by
  have d : ∀ x ∈ Set.uIcc ((1-v)/2) ((1+v)/2), HasDerivAt
      (fun x => -(1-2*x)^3/6) ((1-2*x)^2) x := by
    intro x _
    convert (((((hasDerivAt_id' x).const_mul 2).const_sub 1).pow 3).neg.div_const 6) using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt d
    (by apply Continuous.intervalIntegrable; fun_prop)]
  ring
variable {Ω : Type*} [MeasurableSpace Ω]

theorem lift (ν : Measure Ω) (m : Ω → ℝ) (f : Ω → ℝ)
    (hm : ∀ x, 0 < m x)
    (h : ∀ x, Tendsto (fun R => ∫ u in (4*m x)..R, rate (m x) u / u^3)
       atTop (𝓝 (f x))) :
    (49/(72*π^2)) * (∫ x, f x ∂ν) =
      7/(1440*π^2)*(∫ x, 1/(m x)^2 ∂ν) := by
  have eq : f = (fun x => (1/140:ℝ)*(1/(m x)^2)) := by
    funext x
    rw [tendsto_nhds_unique (h x) (sum_rule (m x) (hm x))]
    ring
  rw [eq,integral_const_mul]
  ring

theorem stress_rival (ν : Measure Ω) (h : Ω → ℝ) (g : Ω → ℝ)
    (i : Integrable (fun x => h x*(g x-h x)) ν)
    (j : Integrable (fun x => h x^2) ν)
    (orth : (∫ x, h x*(g x-h x) ∂ν)=0)
    (p : 0 < ∫ x, h x^2 ∂ν) :
    0 < ∫ x, h x*g x ∂ν := by
  have a : (fun x => h x*g x) =
      (fun x => h x*(g x-h x) + h x^2) := by
    funext x;ring
  rw [a, integral_add i j, orth,zero_add]
  exact p

#print axioms lift
#print axioms stress_rival
#print axioms primitive
#print axioms sum_rule
#print axioms ward
#print axioms blind
#print axioms cut
end Cut
