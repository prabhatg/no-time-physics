import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Real
namespace Cusp

-- N can occur only within the rare translated slab indicated by I.
theorem tangent (N I a : ℝ) (hn : 0 ≤ N) (ha : 0 ≤ a)
    (support : I = 1 ∨ (I = 0 ∧ N = 0)) :
    3 * a^2 * N ≤ N^3 + 2 * a^3 * I := by
  rcases support with h | ⟨h,g⟩
  · rw [h]
    nlinarith [mul_nonneg (sq_nonneg (N-a)) (show 0 ≤ N+2*a by linarith)]
  · rw [h,g]
    ring_nf
    exact le_rfl

variable {Ω : Type*} [MeasurableSpace Ω]

theorem cost (μ : Measure Ω) (N I : Ω → ℝ) (a m : ℝ)
    (ha : 0 ≤ a) (hn : ∀ x, 0 ≤ N x)
    (support : ∀ x, I x = 1 ∨ (I x = 0 ∧ N x = 0))
    (i : Integrable I μ) (j : Integrable N μ) (k : Integrable (fun x => N x ^ 3) μ)
    (demand : m ≤ ∫ x, N x ∂μ)
    (cap : a * (∫ x, I x ∂μ) ≤ m) :
    a^2 * m ≤ ∫ x, N x ^ 3 ∂μ := by
  have h := integral_mono (j.const_mul (3*a^2)) (k.add (i.const_mul (2*a^3)))
    (fun x => tangent _ _ _ (hn x) ha (support x))
  simp only [Pi.add_apply] at h
  rw [integral_const_mul, integral_add k (i.const_mul _), integral_const_mul] at h
  linarith [mul_le_mul_of_nonneg_left demand (sq_nonneg a),
    mul_le_mul_of_nonneg_left cap (sq_nonneg a)]

-- m is the conditional mean. I has probability at most 1/s.
theorem conditional (μ : Measure Ω) (N I : Ω → ℝ) (s m : ℝ)
    (hs : 0 < s) (hm : 0 ≤ m) (hn : ∀ x, 0 ≤ N x)
    (support : ∀ x, I x = 1 ∨ (I x = 0 ∧ N x = 0))
    (i : Integrable I μ) (j : Integrable N μ) (k : Integrable (fun x => N x ^ 3) μ)
    (demand : m ≤ ∫ x, N x ∂μ) (rare : (∫ x, I x ∂μ) ≤ 1/s) :
    m^3 * s^2 ≤ ∫ x, N x ^ 3 ∂μ := by
  have cap : (m*s) * (∫ x, I x ∂μ) ≤ m := by
    refine le_trans (mul_le_mul_of_nonneg_left rare (by positivity : 0 ≤ m*s)) ?_
    exact le_of_eq (by field_simp)
  rw [show m^3*s^2=(m*s)^2*m by ring]
  exact cost μ N I _ _ (by positivity) hn support i j k demand cap

theorem logLoss (w : ℝ → ℝ) (b L : ℝ) (h : 1 ≤ L)
    (iw : IntervalIntegrable w volume 1 L)
    (low : ∀ x ∈ Set.Icc 1 L, b / x ≤ w x) :
    b * Real.log L ≤ ∫ x in (1:ℝ)..L, w x := by
  have hp : (0:ℝ) ∉ Set.uIcc 1 L := by rw [Set.uIcc_of_le h]; simp
  have hu : IntervalIntegrable (fun x : ℝ => x⁻¹) volume 1 L :=
    (continuousOn_inv₀.mono (Set.subset_compl_singleton_iff.mpr hp)).intervalIntegrable
  have g := intervalIntegral.integral_mono_on h (hu.const_mul b) iw
    (fun x hx => by simpa [div_eq_mul_inv] using low x hx)
  rw [intervalIntegral.integral_const_mul, integral_inv hp] at g
  simpa using g

#print axioms tangent
#print axioms cost
#print axioms conditional
#print axioms logLoss
end Cusp

namespace Cusp
-- Power of p, h and r in the Holder product of the three costs.
theorem exponents (q : ℝ) (hq : 2 ≤ q) (hu : q ≤ 3) :
    let a := (q-1)/q
    let b := (3-q)/(2*q)
    let c := a/2
    0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ a+b+c = 1 ∧
    a - (q-1)*(b+c) = 0 ∧ a*(q-1)-2*(q-1)*c = 0 ∧
    1 - 4*(q-1)*a + q*b + (3*q-2)*c = -(3*q^2-8*q+3)/q := by
  dsimp
  have h : 0<q := by linarith
  have hl : 0 ≤ q-1 := by linarith
  have hh : 0 ≤ 3-q := by linarith
  refine ⟨by positivity, by positivity, by positivity, ?_, ?_, ?_, ?_⟩ <;>
    field_simp <;> ring

theorem threshold (q : ℝ) (hq : (4 + Real.sqrt 7)/3 ≤ q) :
    0 ≤ 3*q^2 - 8*q + 3 := by
  have h : Real.sqrt 7 ≤ 3*q-4 := by linarith
  have g := pow_le_pow_left₀ (Real.sqrt_nonneg _) h 2
  rw [Real.sq_sqrt (by norm_num)] at g
  linarith
#print axioms exponents
#print axioms threshold
end Cusp
