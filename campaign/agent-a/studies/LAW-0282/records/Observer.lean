import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Observer

theorem shifted (a b u v : ℝ) :
    (a*u+b*v)*(a*u^3+b*v^3)-(a*u^2+b*v^2)^2 = a*b*u*v*(u-v)^2 := by ring

theorem adjacent (a b u v : ℝ) :
    (a*u^2+b*v^2)*(a*u^4+b*v^4)-(a*u^3+b*v^3)^2 = a*b*u^2*v^2*(u-v)^2 := by ring

theorem blocked (a b u v : ℝ) :
    (a*u^2+b*v^2)*(a*u^6+b*v^6)-(a*u^4+b*v^4)^2 = a*b*u^2*v^2*(u^2-v^2)^2 := by ring

theorem reject (a b u v : ℝ) (ha : 0<a) (hb : b<0) (hv : 0<v) (hu : v < -u) :
    (a*u^2+b*v^2)*(a*u^6+b*v^6)-(a*u^4+b*v^4)^2 < 0 := by
  rw [blocked]
  have h1 : u < 0 := by linarith
  have h2 : 0 < u^2 - v^2 := by nlinarith [mul_pos (sub_pos.mpr hu) (show 0 < -u+v by linarith)]
  have h3 : 0 < u^2 := sq_pos_of_ne_zero h1.ne
  exact mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos
    (mul_neg_of_pos_of_neg ha hb) h3) (sq_pos_of_pos hv)) (sq_pos_of_pos h2)

theorem project (a b r s d z : ℝ) (tr : a+b = r+s+z) :
    (a*d+d*b)-(r+s)*d = z*d := by rw [show r+s=a+b-z by linarith];ring

theorem rootOrder (r t y A : ℝ) (sum : r+t+y=A) (pos : A < y) : t < -r := by linarith

theorem signLoss (g : ℝ) (n : ℕ) : (-g)^(2*n) = g^(2*n) := by rw [pow_mul, pow_mul, neg_sq]

theorem rate (a b : ℝ) : (2*a)*(b/2)=a*b := by ring

theorem fixedStop (a b : ℝ) (ha : 0<a) (hb : 0<b) : a*b < 2*a*b := by nlinarith

#print axioms shifted
#print axioms adjacent
#print axioms blocked
#print axioms reject
#print axioms project
#print axioms rootOrder
#print axioms signLoss
#print axioms rate
#print axioms fixedStop
end Observer
