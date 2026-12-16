import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Cross
-- M+2X conserved on each front. M denotes positive dust rest density.
theorem rise (m n x a : ℝ) (hn : 0 < n) (h : m + 2*x = n + 2*(x+a)) :
    2*a < m := by linarith

-- The future cell must receive each of the two null components.
theorem product (m a b c p q : ℝ) (hm : 0 < m) (ha : 0 < m-2*a)
    (hb : 0 < m-2*b) (hc : 0 < m-2*c) (hp : m*p = (m-2*a)^2)
    (hq : m*q = (m-2*b)^2) (hd : p*q = (m-2*c)^2) :
    m * (a+b-c) = 2*a*b := by
  have sq : ((m-2*a)*(m-2*b))^2 = (m*(m-2*c))^2 := by
    calc
      _ = (m-2*a)^2 * (m-2*b)^2 := by ring
      _ = m^2 * (p*q) := by rw [← hp, ← hq]; ring
      _ = _ := by rw [hd]; ring
  have pos : 0 < (m-2*a)*(m-2*b)+m*(m-2*c) := by positivity
  have z : ((m-2*a)*(m-2*b) - m*(m-2*c)) *
      ((m-2*a)*(m-2*b)+m*(m-2*c)) = 0 := by nlinarith only [sq]
  have t := (mul_eq_zero.mp z).resolve_right (ne_of_gt pos)
  linarith

theorem linearFails (m a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (h : m*(a+b-(a+b)) = 2*a*b) : False := by
  have t : 2*a*b ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) ha) hb
  exact t (by rw [← h, sub_self, mul_zero])

theorem bath (m x d : ℝ) :
    (m-4*d)+(x+d)+3*d=m+x ∧ -(x+d)+d = -x := by
  constructor <;> ring

#print axioms rise
#print axioms product
#print axioms linearFails
#print axioms bath
end Cross
