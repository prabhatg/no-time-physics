import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.IntervalIntegral.IntegrationByParts
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Set
open scoped Interval
noncomputable section
namespace Stability
-- y = sqrt(t - threshold). a denotes sqrt(shell bottom).
-- b = beta. f includes the filter and shell indicator.
theorem thin (a Y : ℝ) (ha : 0 < a) (hY : 0 ≤ Y) (b f : ℝ → ℝ)
    (hf : ∀ y ∈ Icc (0:ℝ) Y, f y ≤ 1)
    (hb : ∀ y ∈ Icc (0:ℝ) Y, 0 ≤ b y ∧ (b y)^2 * a^2 ≤ y^2)
    (hi : IntervalIntegrable (fun y => 4*y*f y*b y/a) volume 0 Y) :
    (∫ y in (0:ℝ)..Y, 4*y*f y*b y/a) ≤ 4*Y^3/(3*a^2) := by
  have hc : Continuous (fun y : ℝ => 4*y^2/a^2) := by fun_prop
  have he : (∫ y in (0:ℝ)..Y, 4*y^2/a^2) = 4*Y^3/(3*a^2) := by
    have hd : ∀ y ∈ uIcc (0:ℝ) Y, HasDerivAt (fun z => 4*z^3/(3*a^2)) (4*y^2/a^2) y := by
      intro y _
      convert (((hasDerivAt_id' y).pow 3).const_mul 4).div_const (3*a^2) using 1
      field_simp
      ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hc.intervalIntegrable _ _)]
    simp
  rw [← he]
  apply intervalIntegral.integral_mono_on hY hi (hc.intervalIntegrable _ _)
  intro y hy
  obtain ⟨u,v⟩ := hb y hy
  have s : b y*a ≤ y := by
    by_contra! p
    have t := mul_pos (sub_pos.mpr p) (show 0 < b y*a+y by linarith [hy.1])
    nlinarith
  have m := mul_le_mul_of_nonneg_right (hf y hy) (mul_nonneg u ha.le)
  have e : f y*b y*a ≤ y := by nlinarith
  rw [div_le_div_iff₀ ha (pow_pos ha 2)]
  nlinarith only [mul_le_mul_of_nonneg_left e (mul_nonneg hy.1 ha.le)]

-- t in [a^2, 2a^2], d is the split in squared mass.
theorem thick (a d l u : ℝ) (ha : 0 < a) (hd : 0 < d) (hlu : l ≤ u)
    (b f : ℝ → ℝ) (hf : ∀ t ∈ Icc l u, 0 ≤ f t)
    (hb : ∀ t ∈ Icc l u, 0 ≤ b t ∧ d ≤ (b t)^2*t ∧ t ≤ 2*a^2)
    (hi : IntervalIntegrable (fun t => f t*(2*b t)/a) volume l u)
    (hj : IntervalIntegrable (fun t => f t*(b t)^3/6) volume l u) :
    (∫ t in l..u, f t*(2*b t)/a) ≤ (24*a/d)*(∫ t in l..u, f t*(b t)^3/6) := by
  rw [← intervalIntegral.integral_const_mul]
  apply intervalIntegral.integral_mono_on hlu hi (hj.const_mul _)
  intro t ht
  obtain ⟨p,q,r⟩ := hb t ht
  have e := q.trans (mul_le_mul_of_nonneg_left r (sq_nonneg (b t)))
  have m := mul_le_mul_of_nonneg_left e (mul_nonneg (hf t ht) p)
  rw [div_mul_div_comm, div_le_div_iff₀ ha (by positivity)]
  nlinarith only [m]

-- Radial 3D wave u, vanishing at the outer boundary. Real and imaginary
-- parts are treated separately, ray by ray.
theorem hardy (R : ℝ) (hr : 0 ≤ R) (u v : ℝ → ℝ)
    (hu : Continuous u) (hv : Continuous v) (hR : u R = 0)
    (hd : ∀ x : ℝ, HasDerivAt u (v x) x) :
    (∫ x in (0:ℝ)..R, u x ^ 2) ≤ 4 * ∫ x in (0:ℝ)..R, x^2 * v x^2 := by
  let D := fun x : ℝ => u x^2 + x*(2*u x*v x)
  have hc : Continuous D := by unfold D; fun_prop
  have h : ∀ x ∈ uIcc (0:ℝ) R, HasDerivAt (fun y => y*u y^2) (D x) x := by
    intro x _
    convert (hasDerivAt_id' x).mul ((hd x).pow 2) using 1
    unfold D
    ring
  have hz := intervalIntegral.integral_eq_sub_of_hasDerivAt h (hc.intervalIntegrable _ _)
  simp only [hR, zero_pow (by decide : 2 ≠ 0), mul_zero, zero_mul, sub_zero] at hz
  have f : Continuous (fun x => u x ^ 2) := by fun_prop
  have g : Continuous (fun x : ℝ => x^2 * v x^2) := by fun_prop
  have j : (∫ x in (0:ℝ)..R, u x^2) ≤
      ∫ x in (0:ℝ)..R, 4*(x^2*v x^2) + 2*D x := by
    apply intervalIntegral.integral_mono_on hr (f.intervalIntegrable _ _)
      (((continuous_const.mul g).add (continuous_const.mul hc)).intervalIntegrable _ _)
    intro x _
    unfold D
    nlinarith [sq_nonneg (u x+2*x*v x)]
  rw [intervalIntegral.integral_add ((continuous_const.mul g).intervalIntegrable _ _)
       ((continuous_const.mul hc).intervalIntegrable _ _),intervalIntegral.integral_const_mul,
       intervalIntegral.integral_const_mul, hz, mul_zero, add_zero] at j
  exact j

-- Kinetic + Coulomb + a subcritical short-range attraction.
theorem hamiltonian (R a c : ℝ) (hr : 0 ≤ R) (hc : 0 ≤ c) (hc1 : c ≤ 1)
    (u v W : ℝ → ℝ) (hu : Continuous u) (hv : Continuous v) (hR : u R = 0)
    (hd : ∀ x : ℝ, HasDerivAt u (v x) x)
    (hw : IntervalIntegrable W volume 0 R)
    (bound : ∀ x ∈ Icc (0:ℝ) R, W x ≤ (c/4)*u x^2) :
    (∫ x in (0:ℝ)..R, x^2*v x^2) - (∫ x in (0:ℝ)..R, W x) -
      (1-c)*a*(∫ x in (0:ℝ)..R, 2*x*u x^2) ≥
      -(1-c)*a^2*(∫ x in (0:ℝ)..R, x^2*u x^2) := by
  let D := fun x : ℝ => 2*x*u x^2 + x^2*(2*u x*v x)
  have hf : Continuous D := by unfold D; fun_prop
  have h : ∀ x ∈ uIcc (0:ℝ) R, HasDerivAt (fun y => y^2*u y^2) (D x) x := by
    intro x _
    convert ((hasDerivAt_id' x).pow 2).mul ((hd x).pow 2) using 1
    unfold D
    ring
  have hz := intervalIntegral.integral_eq_sub_of_hasDerivAt h (hf.intervalIntegrable _ _)
  simp only [hR, zero_pow (by decide : 2 ≠ 0), mul_zero, zero_mul, sub_zero] at hz
  have h0 : Continuous (fun x => u x^2) := by fun_prop
  have h1 : Continuous (fun x : ℝ => 2*x*u x^2) := by fun_prop
  have h2 : Continuous (fun x : ℝ => x^2*v x^2) := by fun_prop
  have h3 : Continuous (fun x : ℝ => x^2*u x^2) := by fun_prop
  have short := intervalIntegral.integral_mono_on hr hw
    ((continuous_const.mul h0).intervalIntegrable _ _) bound
  rw [intervalIntegral.integral_const_mul] at short
  have hh := hardy R hr u v hu hv hR hd
  have eq : (∫ x in (0:ℝ)..R, a*(2*x*u x^2)) ≤
      ∫ x in (0:ℝ)..R, (x^2*v x^2 + a^2*(x^2*u x^2)) + a*D x := by
    apply intervalIntegral.integral_mono_on hr ((continuous_const.mul h1).intervalIntegrable _ _)
      (((h2.add (continuous_const.mul h3)).add (continuous_const.mul hf)).intervalIntegrable _ _)
    intro x _
    unfold D
    nlinarith only [sq_nonneg (x*v x+a*x*u x)]
  rw [intervalIntegral.integral_const_mul,
      intervalIntegral.integral_add ((h2.add (continuous_const.mul h3)).intervalIntegrable _ _)
        ((continuous_const.mul hf).intervalIntegrable _ _),
      intervalIntegral.integral_add (h2.intervalIntegrable _ _)
        ((continuous_const.mul h3).intervalIntegrable _ _),
      intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul, hz] at eq
  nlinarith only [short,mul_le_mul_of_nonneg_left hh hc,
    mul_le_mul_of_nonneg_left eq (sub_nonneg.mpr hc1)]
#print axioms hamiltonian
#print axioms thin
#print axioms thick
#print axioms hardy
end Stability
