import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Strip
noncomputable section

-- z=x+i y and F=u+i v. The real and imaginary parts of t/(z+tF).
def den (x y u v t : ℝ) := (x+t*u)^2+(y+t*v)^2

theorem charged (x y u v t : ℝ) (ht : 0≤t) (hx : t<x) (hu : -1≤u) :
    0 < den x y u v t ∧ 0 ≤ t*(x+t*u)/den x y u v t := by
  have r : 0<x+t*u := by nlinarith [mul_nonneg ht (show 0≤1+u by linarith)]
  have hd : 0 < den x y u v t :=
    add_pos_of_pos_of_nonneg (pow_pos r _) (sq_nonneg _)
  exact ⟨hd, div_nonneg (mul_nonneg ht r.le) hd.le⟩

theorem regular (μ : Measure ℝ) (η x y u v : ℝ) (hη : 0<η)
    (hu : -1≤u) (ht : ∀ᵐ t ∂μ, 0≤t ∧ t<x) :
    0 < η + ∫ t, t*(x+t*u)/den x y u v t ∂μ := by
  apply add_pos_of_pos_of_nonneg hη
  apply integral_nonneg_of_ae
  filter_upwards [ht] with t h
  exact (charged x y u v t h.1 h.2 hu).2

-- On the lip x<0, y=0, Im F=v<0. The imaginary part is positive.
theorem wrongSign (μ : Measure ℝ) (x u v : ℝ) (hv : v<0)
    (hi : Integrable (fun t => t^2*(-v)/den x 0 u v t) μ)
    (matter : ¬ ∀ᵐ t ∂μ, t=0) :
    0 < ∫ t, t^2*(-v)/den x 0 u v t ∂μ := by
  have hp : ∀ᵐ t ∂μ, 0 ≤ t^2*(-v)/den x 0 u v t := by
    filter_upwards with t
    unfold den
    exact div_nonneg (mul_nonneg (sq_nonneg _) (neg_nonneg.mpr hv.le))
      (add_nonneg (sq_nonneg _) (sq_nonneg _))
  refine lt_of_le_of_ne (integral_nonneg_of_ae hp) ?_
  intro e
  have hz := (integral_eq_zero_iff_of_nonneg_ae hp hi).mp e.symm
  apply matter
  filter_upwards [hz] with t h
  by_contra hn
  have hd : 0 < den x 0 u v t := by
    unfold den
    rw [zero_add]
    exact add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero (mul_ne_zero hn hv.ne))
  exact (div_pos (mul_pos (sq_pos_of_ne_zero hn) (neg_pos.mpr hv)) hd).ne' h

-- D(z)=1/[z(A+iB)] on the upper lip z=−s.
theorem dressed (s a b : ℝ) (hs : 0<s) (hb : 0<b) :
    let x := -a/(s*(a^2+b^2))
    let y := b/(s*(a^2+b^2))
    (-s)*(a*x-b*y)=1 ∧ a*y+b*x=0 ∧ 0 < y := by
  have h : 0<a^2+b^2 := add_pos_of_nonneg_of_pos (sq_nonneg _) (pow_pos hb _)
  dsimp
  refine ⟨?_,?_,by positivity⟩
  · field_simp
    ring
  · field_simp
    ring

#print axioms charged
#print axioms regular
#print axioms wrongSign
#print axioms dressed
end
end Strip
