import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
namespace Split
theorem matrix (c x y : ℝ) (p : 0 ≤ c) :
    0 ≤ c*x^2-2*c*x*y+c*y^2 := by
  nlinarith [mul_nonneg p (sq_nonneg (x-y))]

theorem monotone (q r s : ℝ) (p : 0≤s) (h : q≤r) :
    q*(r+s)≤r*(q+s) := by nlinarith

theorem gap (a b k l d e : ℝ)
    (hk : k≤l) (u : e≤k*b^2) (v : l*a^2 ≤ 1.01*d) :
    e*a^2 ≤ 1.01*d*b^2 := by
  calc
    _ ≤ k*b^2*a^2 := mul_le_mul_of_nonneg_right u (sq_nonneg a)
    _ ≤ l*a^2*b^2 := by nlinarith [mul_le_mul_of_nonneg_right hk (mul_nonneg (sq_nonneg a) (sq_nonneg b))]
    _ ≤ _ := mul_le_mul_of_nonneg_right v (sq_nonneg b)

theorem floor (a b d e : ℝ) (hb : 0<b) (he : 0≤e) (h : e≤0.01*b)
    (g : e*a^2≤1.01*d*b^2) :
    29744*e-13120*d ≤ 0.01*(36110*b-18186*a) ∨
    29744*e-13120*d ≤ 0 := by
  have t : (29744*e-13120*d)*b ≤ e*(36110*b-18186*a) := by
    apply le_of_mul_le_mul_right _ hb
    nlinarith [mul_nonneg he (sq_nonneg (a-0.7*b)),
      mul_nonneg he (sq_nonneg b), mul_nonneg (show 0≤d by
        by_contra! bad
        nlinarith [mul_neg_of_neg_of_pos bad (show 0<b^2 by nlinarith),
          mul_nonneg he (sq_nonneg a)]) (sq_nonneg b)]
  by_cases p : 0≤36110*b-18186*a
  · left
    apply le_of_mul_le_mul_right _ hb
    nlinarith [mul_le_mul_of_nonneg_right h p]
  · right
    apply le_of_mul_le_mul_right _ hb
    nlinarith [mul_nonpos_of_nonneg_of_nonpos he (le_of_not_ge p)]

theorem incompat (x a b c d e : ℝ)
    (hx : 0<x) (hu : x≤1.01) (hb : 0<b) (he : 0≤e) (h : e≤0.01*b)
    (hc : c≤0.01*x) (g : e*a^2≤1.01*d*b^2)
    (p : 0.439≤x-4*a+3)
     (s : a-4*b+3≤0.03)
    (auto : 1421*((x-c)-4*(a-d)+3)-180 ≤ 7436*((a-d)-4*(b-e)+3)) :
    False := by
  rcases floor a b d e hb he h g with u|u <;> linarith
#print axioms matrix
#print axioms monotone
#print axioms gap
#print axioms floor
#print axioms incompat
end Split
