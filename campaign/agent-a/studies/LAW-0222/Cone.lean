import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory
namespace Cone

theorem row (d : ℝ) (hd : 0 ≤ d) :
    (∫ t in (0:ℝ)..d, t/(1+t)^3) = (d/(1+d))^2/2 := by
  have e : (∫ t in (0:ℝ)..d, t/(1+t)^3) = (d/(1+d))^2/2 - (0/(1+0:ℝ))^2/2 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun x : ℝ => (x/(1+x))^2/2)
    · intro t ht
      rw [Set.uIcc_of_le hd] at ht
      have ht0 : 0 < 1+t := by linarith [ht.1]
      convert (((hasDerivAt_id' t).div ((hasDerivAt_id' t).const_add 1) ht0.ne').pow 2).div_const 2 using 1
      field_simp
      ring
    · apply ContinuousOn.intervalIntegrable
      intro t ht
      rw [Set.uIcc_of_le hd] at ht
      exact continuousWithinAt_id.div ((continuousWithinAt_const.add continuousWithinAt_id).pow 3)
        (pow_ne_zero _ (by linarith [ht.1] : (1+t:ℝ) ≠ 0))
  simpa using e

theorem tail (d : ℝ) (hd : 0 ≤ d) :
    (1+d)/(1+d/2)^2 + 2*(∫ t in (0:ℝ)..d/2, t/(1+t)^3) = 1 := by
  rw [row _ (by linarith)]
  have h : 0 < 1+d/2 := by linarith
  field_simp
  ring

-- Bounded difference of interior solutions has supremum M.
theorem unique (d M : ℝ) (hd : 0 ≤ d) (hm : 0 ≤ M)
    (bound : M ≤ 2*(∫ t in (0:ℝ)..d/2, t/(1+t)^3)*M) : M=0 := by
  have h : 0 < (1+d)/(1+d/2)^2 := by positivity
  by_contra e
  nlinarith [mul_pos h (lt_of_le_of_ne hm (Ne.symm e)),congrArg (fun x : ℝ => x*M) (tail d hd)]

noncomputable def density (y t : ℝ) := t/(1-y*t)
theorem smooth (y : ℝ) (hy : y<1) (h : 0≤y) (t : ℝ) (ht : t ∈ Set.uIcc (0:ℝ) 1) :
    0 < 1-y*t := by
  rw [Set.uIcc_of_le zero_le_one] at ht
  nlinarith [ht.2]

theorem volume (y : ℝ) (h : 0<y) (hy : y<1) :
    (∫ t in (0:ℝ)..1, density y t) = (-log (1-y)-y)/y^2 := by
  let F := fun t : ℝ => (-log (1-y*t)-y*t)/y^2
  have e : (∫ t in (0:ℝ)..1, density y t) = F 1 - F 0 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro t ht
      have p := smooth y hy h.le t ht
      have g := (hasDerivAt_id' t).const_mul y
      convert ((((g.const_sub 1).log p.ne').neg.sub g).div_const (y^2)) using 1
      unfold density
      field_simp
      ring
    · apply ContinuousOn.intervalIntegrable
      intro t ht
      exact continuousWithinAt_id.div (continuousWithinAt_const.sub (continuousWithinAt_const.mul
        continuousWithinAt_id)) (smooth y hy h.le t ht).ne'
  simpa [F] using e

theorem identify (y z : ℝ) (h : 0<y) (k : y<z) (l : z<1) :
    (-log (1-y)-y)/y^2 + (z-y)/3 ≤ (-log (1-z)-z)/z^2 := by
  have i (a : ℝ) (ha : 0<a) (hb : a<1) : IntervalIntegrable (density a) MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    intro t ht
    exact continuousWithinAt_id.div (continuousWithinAt_const.sub (continuousWithinAt_const.mul
      continuousWithinAt_id)) (smooth a hb ha.le t ht).ne'
  have j : IntervalIntegrable (fun t : ℝ => (z-y)*t^2) MeasureTheory.volume 0 1 :=
    (continuous_const.mul (continuous_id.pow 2)).intervalIntegrable _ _
  have u : (∫ t in (0:ℝ)..1, (z-y)*t^2) = (z-y)/3 := by
    rw [intervalIntegral.integral_const_mul,integral_pow]
    norm_num
    ring
  rw [← volume y h (k.trans l),← volume z (h.trans k) l,← u,
      ← intervalIntegral.integral_add (i y h (k.trans l)) j]
  apply intervalIntegral.integral_mono_on zero_le_one ((i y h (k.trans l)).add j) (i z (h.trans k) l)
  intro t ht
  have p : 0 < 1-y*t := by nlinarith [ht.2]
  have q : 0 < 1-z*t := by nlinarith [ht.2]
  have r : (1-y*t)*(1-z*t) ≤ 1 :=
    (mul_le_of_le_one_left q.le (by nlinarith [ht.1])).trans (by nlinarith [ht.1])
  have a := mul_le_mul_of_nonneg_left r (show 0 ≤ (z-y)*t^2 from
    mul_nonneg (sub_nonneg.mpr k.le) (sq_nonneg t))
  change t/(1-y*t)+(z-y)*t^2 ≤ t/(1-z*t)
  field_simp
  rw [div_le_div_iff₀ p q]
  linarith

#print axioms row
#print axioms tail
#print axioms unique
#print axioms volume
#print axioms identify
end Cone

namespace Cone
-- Exact transverse-average normalization of the sheet for reciprocal affine scale factor.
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

theorem logarithms (c d : ℝ) (r : c=1/6) (k : d=1/8) :
    (1/2:ℝ)*c+d+2*c*(1/2)=3/8 ∧
    (1/2:ℝ)*(1/12)*24=1 ∧ (4:ℝ)*24*2*(3/8)*(-1/12)= -6 := by
  rw [r,k]
  norm_num

#print axioms affine
#print axioms logarithms
end Cone
