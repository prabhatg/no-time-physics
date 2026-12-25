import Mathlib
namespace L484

-- An address square has at most one third of its weight in the singlet.
theorem weight (t p : ℝ) (hp : 3*p ≤ t^2) :
    t^2 / 3 ≤ t^2 - 2*p := by linarith

theorem budget {ι : Type} [Fintype ι] (t p : ι → ℝ)
    (ht : ∀ i, t i ≤ 1) (ht0 : ∀ i, 0 ≤ t i)
    (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, t i = 3) :
    ∑ i, ((t i)^2 - 2*p i) ≤ 3 := by
  calc
    _ ≤ ∑ i, t i := by
      apply Finset.sum_le_sum
      intro i _
      nlinarith [ht i, ht0 i, hp i]
    _ = 3 := hn

theorem traceBound {ι : Type} [Fintype ι] (w : ι → ℝ) (z : ι → ℂ)
    (hw : ∀ i, 0 ≤ w i) (hz : ∀ i, ‖z i‖ ≤ 1)
    (T : ℝ) (hs : ∑ i, w i ≤ T) :
    ‖((T - ∑ i, w i : ℝ) : ℂ) + ∑ i, (w i : ℂ) * z i‖ ≤ T := by
  apply le_trans (norm_add_le _ _)
  rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (sub_nonneg.mpr hs)]
  have hh : ‖∑ i, (w i : ℂ) * z i‖ ≤ ∑ i, w i := by
    apply le_trans (norm_sum_le _ _)
    apply Finset.sum_le_sum
    intro i _
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hw i)]
    exact mul_le_of_le_one_right (hw i) (hz i)
  linarith

theorem ceiling (x y : ℝ) (x0 : 0 ≤ x) (hx : x ≤ 4) (hy : y ≤ 6) :
    (y+x^2)/42 ≤ 11/21 := by nlinarith

theorem ceilingSharp : ((6:ℝ)+4^2)/42 = 11/21 := by norm_num

theorem spectrum (b d : ℝ) (hd : d ≠ 0) (h : b*(b+d)=0) :
    (2*b+d/3)*(b/2+d/3)*(b/2-d/3) ≠ 0 := by
  rcases mul_eq_zero.mp h with hb|hb
  · subst b
    simp [hd]
  · have hb' : b = -d := by linarith
    rw [hb']
    intro h0
    rcases mul_eq_zero.mp h0 with hx|hx
    · rcases mul_eq_zero.mp hx with hh|hh
      · apply hd; linarith
      · apply hd; linarith
    · apply hd; linarith

theorem frozenThree (rk pt : ℕ) (b d : ℝ)
    (dim : rk ≤ 3) (dim' : pt ≤ 3)
    (ordinary : b*(b+d) ≠ 0 → rk = 6)
    (transpose : (2*b+d/3)*(b/2+d/3)*(b/2-d/3) ≠ 0 → pt = 9) :
    d = 0 := by
  by_contra h
  by_cases hz : b*(b+d) = 0
  · have := transpose (spectrum b d h hz)
    omega
  · have := ordinary hz
    omega

theorem leakage (b d : ℝ) (hd : 0 < d) (hb : 2*d ≤ 3*b) :
    10*d^2/3 ≤ (6*b+d)^2/3 - ((b+d)^2 + 5*b^2) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (show 0 ≤ 6*b+6*d by linarith)]

theorem memory (D M h f t : ℝ) (ht : 0 < t) (hm : t < M)
    (cs : ((M-1)*(h-f))^2 ≤ (D-1)*(t*(M-t))) :
    1 + (M-1)^2*(h-f)^2/(t*(M-t)) ≤ D := by
  rw [add_comm, ← le_sub_iff_add_le, div_le_iff₀ (mul_pos ht (sub_pos.mpr hm)), ← mul_pow]
  exact cs

theorem noBridge (M h f t : ℝ) (hm : 1 < M)
    (cs : ((M-1)*(h-f))^2 ≤ (1-1)*(t*(M-t))) : h=f := by
  have e : (M-1)*(h-f)=0 := by nlinarith [sq_nonneg ((M-1)*(h-f))]
  rcases mul_eq_zero.mp e with a|a
  · linarith
  · linarith

theorem tracePrice (N D s : ℝ) (hn : 0 < N) (hs : s ≤ D) : s/N ≤ D/N :=
  div_le_div_of_nonneg_right hs hn.le

theorem recoil (p q m : ℝ) :
    (q+p = p+q) ∧ (q^2/(2*m)+p^2/(2*m)=p^2/(2*m)+q^2/(2*m)) :=
  ⟨add_comm _ _, add_comm _ _⟩

end L484
#print axioms L484.weight
#print axioms L484.budget
#print axioms L484.traceBound
#print axioms L484.ceiling
#print axioms L484.ceilingSharp
#print axioms L484.spectrum
#print axioms L484.frozenThree
#print axioms L484.leakage
#print axioms L484.memory
#print axioms L484.noBridge
#print axioms L484.tracePrice
#print axioms L484.recoil
