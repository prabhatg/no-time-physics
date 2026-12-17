import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Shape

theorem partialOrder (x y k t r p : ℝ)
    (hx : x < 0) (hy : y < x) (hk : 0 < k) (ht : 0 < t)
    (h1 : t*(k+x^2)=p) (h2 : r*(k+y^2)=p) : r < t := by
  have a : 0 < y^2-x^2 := by
    nlinarith [mul_pos (sub_pos.mpr hy) (show 0 < -x-y by linarith)]
  have b : 0 < k+y^2 := by nlinarith
  apply lt_of_mul_lt_mul_right _ b.le
  nlinarith [mul_pos ht a]

theorem scaling (x y k t r l : ℝ)
    (h : x^2+k^2 ≠ 0)
    (hy : y=l*x) (hr : r*(y^2+(l*k)^2)=t*(x^2+k^2)) :
    r*l^2=t := by
  apply mul_right_cancel₀ h
  rw [hy] at hr
  linarith

theorem signedPole (x u v c : ℝ)
    (hx : 0 < x) (hu : 0 < u) (hv : 0 < v) (hc : 0 < c) :
    c*(-x)*(-x-u)*(-x-v) < 0 := by
  have hn := mul_neg_of_pos_of_neg hc (neg_neg_of_pos hx)
  exact mul_neg_of_pos_of_neg (mul_pos_of_neg_of_neg hn (by linarith)) (by linarith)

theorem identical (a b c x u v : ℝ) (he : x=0 ∨ x=u ∨ x=v)
    (ha : b=a+c*x*(x-u)*(x-v)) : b=a := by
  rcases he with h|h|h <;> rw [ha,h] <;> ring

-- Two independent phase samples and threshold: a signed perturbation in the nullspace.
def minor (a b c d e f g h i : ℝ) : ℝ :=
  a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

theorem null4 (a b c d e f g h i j k l : ℝ) :
    let A := minor b c d f g h j k l
    let B := -minor a c d e g h i k l
    let C := minor a b d e f h i j l
    let D := -minor a b c e f g i j k
    a*A+b*B+c*C+d*D=0 ∧ e*A+f*B+g*C+h*D=0 ∧ i*A+j*B+k*C+l*D=0 := by
  simp only [minor]
  constructor
  · ring
  constructor <;> ring

#print axioms partialOrder
#print axioms scaling
#print axioms signedPole
#print axioms identical
#print axioms null4
end Shape
