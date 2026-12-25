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

namespace L484
-- Oriented edges (dx,dy) of an axis walk in units of one step.
def walk (x y c : ℤ) : List (ℤ × ℤ) → ℤ
  | [] => c
  | (u,v)::w => walk (x+u) (y+v) (c+x*v) w

def pathArea (x : ℤ) : List (ℤ × ℤ) → ℤ
  | [] => 0
  | (u,v)::w => x*v + pathArea (x+u) w

theorem area (w : List (ℤ × ℤ)) (x y c : ℤ) :
    walk x y c w = c + pathArea x w := by
  induction w generalizing x y c with
  | nil => simp [walk, pathArea]
  | cons a w ih =>
    obtain ⟨u,v⟩ := a
    simp only [walk, pathArea, ih]
    ring

theorem rectangle (x y a b : ℤ) :
    walk x y 0 [(a,0),(0,b),(-a,0),(0,-b)] = a*b := by
  rw [area]
  simp only [pathArea]
  ring

theorem disjoint (x u : ℝ) (a : -1/2 < x) (b : x < 1/2)
    (c : -1/2 < x-u) (d : x-u < 1/2) : |u| < 1 := by
  rw [abs_lt]
  constructor <;> linarith

theorem overlap (u : ℝ) : 0 < Real.exp (-(u^2)/8) ∧ Real.exp (-(u^2)/8) ≤ 1 := by
  exact ⟨Real.exp_pos _, Real.exp_le_one_iff.mpr (by nlinarith [sq_nonneg u])⟩

theorem contact (u : ℝ) : Real.exp (-(u^2)/4) = (Real.exp (-(u^2)/8))^2 := by
  rw [pow_two (Real.exp _), ← Real.exp_add]
  congr 1
  ring

theorem gram (x y u v : ℝ) :
    (x^2+y^2)*(u^2+v^2) - (x*u+y*v)^2 = (x*v-y*u)^2 := by ring

end L484
#print axioms L484.area
#print axioms L484.rectangle
#print axioms L484.disjoint
#print axioms L484.overlap
#print axioms L484.contact
#print axioms L484.gram
