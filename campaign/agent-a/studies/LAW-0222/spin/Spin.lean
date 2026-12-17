import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology
namespace Spin

-- Exact coefficient extraction including continuous Taylor remainders.
theorem slope (k : ℝ) (a d : ℝ → ℝ) (ha : ContinuousAt a 0) (hd : ContinuousAt d 0) :
    Tendsto (fun y : ℝ =>
      ((1+k^2*y/2+y^2*d y)/(1+y/6+y^2*a y)-1)/y)
      (𝓝[≠] 0) (𝓝 (k^2/2-1/6)) := by
  let S (y : ℝ) := 1+y/6+y^2*a y
  have h0 : S 0 ≠ 0 := by simp [S]
  have c : ContinuousAt S 0 := by unfold S; fun_prop
  let r (y : ℝ) := (k^2/2-1/6+y*(d y-a y))/S y
  have e : ContinuousAt r 0 := by unfold r; apply ContinuousAt.div _ c h0; fun_prop
  have h : Tendsto r (𝓝[≠] 0) (𝓝 (k^2/2-1/6)) := by
    have v := e.continuousWithinAt (s := ({0}:Set ℝ)ᶜ)
    simpa only [ContinuousWithinAt,show r 0 = k^2/2-1/6 by simp [r,S]] using v
  apply h.congr'
  filter_upwards [self_mem_nhdsWithin,mem_nhdsWithin_of_mem_nhds (c.eventually_ne h0)] with y hy ns
  have p : y ≠ 0 := hy
  unfold r S at *
  rw [eq_div_iff p, div_mul_eq_mul_div, eq_sub_iff_add_eq, div_add_one ns, div_left_inj' ns]
  ring

theorem relay (k z t : ℝ) (ht : 0<t) :
    8/t*((z-((k+z)^2+(-k+z)^2)*t/16)+t/24-z) = 1/3-k^2-z^2 := by
  field_simp
  ring
theorem radial (t : ℝ) :
    8*(∫ u : ℝ in (0:ℝ)..t/2, u) = t^2 := by
  rw [integral_id]; ring

theorem ward (k w : ℝ) (hw : w ≠ 0) :
    (2-k)*w = 0 ↔ k=2 := by
  rw [mul_eq_zero,or_iff_left hw]
  constructor <;> intro <;> linarith

theorem ghost (x y : ℝ) : (2*x+2*y)/2 - y = x := by ring
theorem coeffs :
    let B := fun k : ℝ => -2*(k^2/2-1/6)
    B 0=1/3 ∧ -B 1=2/3 ∧ B 2= -11/3 ∧ B 2 + B 0= -10/3 := by
  norm_num
theorem adjoint (a b c : ℝ) (h : a+b+c=0) :
    2*((a-b)^2+(b-c)^2+(c-a)^2) = 6*(a^2+b^2+c^2) := by
  nlinarith [show (a+b+c)^2=0 by rw [h]; ring]

-- Supporting monotone comparisons.
theorem inc (f g : ℝ → ℝ) (h : ∀ x, HasDerivAt f (g x) x)
    (hpos : ∀ x, 0 ≤ x → 0 ≤ g x) (z : ℝ) (hz : 0 ≤ z) : f 0 ≤ f z := by
  have m : MonotoneOn f (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · exact fun y _ => (h y).continuousAt.continuousWithinAt
    · exact fun y _ => (h y).differentiableAt.differentiableWithinAt
    · intro y hy
      have b := interior_subset hy
      rw [(h y).deriv]
      exact hpos y b
  exact m (by simp) hz hz

theorem hyper (y : ℝ) (hy : 0 ≤ y) : 3*sinh y ≤ y*(cosh y+2) := by
  have a (t : ℝ) (ht : 0 ≤ t) : 0 ≤ t*cosh t-sinh t := by
    have h := inc _ _ (fun u => ((hasDerivAt_id' u).mul
      (hasDerivAt_cosh u)).sub (hasDerivAt_sinh u))
      (by intro u hu; simp only [one_mul]; nlinarith [sinh_nonneg_iff.mpr hu]) t ht
    simpa using h
  have b (t : ℝ) (ht : 0 ≤ t) : 2*cosh t ≤ t*sinh t+2 := by
    have h := inc _ _ (fun u => ((hasDerivAt_id' u).mul
      (hasDerivAt_sinh u)).sub ((hasDerivAt_cosh u).const_mul 2))
      (by intro u hu; linarith [a u hu]) t ht
    simp at h
    linarith
  have h := inc _ _ (fun u => ((hasDerivAt_id' u).mul
    ((hasDerivAt_cosh u).add_const 2)).sub ((hasDerivAt_sinh u).const_mul 3))
    (by intro u hu; linarith [b u hu]) y hy
  simp at h
  linarith

theorem chord (y r : ℝ) (hy : 0<y) (hr : 0<r) (hu : r<1) :
    exp (-y*r) < 1-(1-exp (-y))*r := by
  have e := exp_pos (-y*r)
  have a := mul_lt_mul_of_pos_right (add_one_lt_exp (show y*r ≠ 0 by positivity)) e
  rw [← exp_add, show y*r+ -y*r=0 by ring, exp_zero] at a
  have b := mul_le_mul_of_nonneg_right (add_one_le_exp (y*r-y)) e.le
  rw [← exp_add, show y*r-y+ -y*r= -y by ring] at b
  linarith [mul_lt_mul_of_pos_left a (show 0<1-r by linarith),mul_le_mul_of_nonneg_left b hr.le]

theorem strict (y : ℝ) (hy : 0<y) :
    (∫ t : ℝ in (0:ℝ)..1, exp (-y*t^2)) < (2+exp (-y))/3 := by
  have a : (∫ t : ℝ in (0:ℝ)..1, 1-(1-exp (-y))*t^2)=(2+exp (-y))/3 := by
    rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable; fun_prop)
          (by apply Continuous.intervalIntegrable; fun_prop), intervalIntegral.integral_const_mul,
          integral_pow, intervalIntegral.integral_const]
    norm_num
    ring
  rw [← a]
  apply intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
    (by norm_num) (by fun_prop) (by fun_prop)
  · intro t ht
    rcases lt_or_eq_of_le ht.2 with h|h
    · exact (chord y (t^2) hy (by have := ht.1; positivity)
        (by nlinarith [ht.1])).le
    · rw [h]; simp
  · refine ⟨1/2,by constructor <;> norm_num,?_⟩
    exact chord _ _ hy (by norm_num) (by norm_num)

theorem dirac (y : ℝ) (hy : 0<y) :
    (1+exp (-y))/2 + y/2*(∫ t : ℝ in (0:ℝ)..1, exp (-y*t^2)) <
      y/2*(1+exp (-y))/(1-exp (-y)) := by
  have s := mul_lt_mul_of_pos_left (strict y hy) (show 0<y/2 by positivity)
  refine lt_of_lt_of_le (add_lt_add_left s ((1+exp (-y))/2)) ?_
  have h : 0 < 1-exp (-y) := sub_pos.mpr (by simpa using exp_lt_one_iff.mpr (neg_lt_zero.mpr hy))
  rw [le_div_iff₀ h]
  have b := mul_le_mul_of_nonneg_right (hyper y hy.le) (exp_pos (-y)).le
  rw [Real.sinh_eq,Real.cosh_eq] at b
  have m : exp y * exp (-y) = 1 := by rw [← exp_add, add_neg_cancel, exp_zero]
  linarith [congrArg (fun a : ℝ => y*a) m]
#print axioms slope
#print axioms relay
#print axioms radial
#print axioms ward
#print axioms ghost
#print axioms coeffs
#print axioms adjoint
#print axioms hyper
#print axioms chord
#print axioms strict
#print axioms dirac
end Spin
