import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Pivot

theorem translation (p pp v x g : ℝ)
    (a : pp = 3*(g-p)) :
    (pp*x+p*v)+3*(p*x)=3*g*x+p*v := by rw [a];ring

theorem background (F G k s h H : ℝ) (e : 3*H^2=k) :
    -k*F*G*s+s*(3*H^2*F*G-3*h*s) = -3*h*s^2 := by
  linear_combination F*G*s*e

theorem action (k J D : ℝ) (a : J=2*k*D) :
    D*(-6*k) = -3*J := by rw [a];ring

theorem kick (p z a w k j : ℝ) :
    ((w-k)*z-j)-w*z-a*(k*(p+a*z)) = -k*z-j-a*k*(p+a*z) := by ring

theorem exchange (z p a j k : ℝ) :
    z*(k*(p+a*z))+p*(-k*z-j-a*k*(p+a*z))+(p+a*z)*j =
    a*k*(z^2-p^2)-a^2*k*p*z+a*z*j := by ring

theorem heat (a z c o v : ℝ) :
    4*v*(a*z*o*c-v*c^2)=(a*z*o)^2-(2*v*c-a*z*o)^2 := by ring

theorem envelope (x y A B r : ℝ) (h : 0 ≤ B) (l : x ≤ r) (m : 0 ≤ y) :
    A*y+B*x*y ≤ (A+B*r)*y := by
  nlinarith [mul_nonneg (mul_nonneg h (sub_nonneg.mpr l)) m]

theorem mass (g B n m r : ℝ) (hg : 0 ≤ g) (hb : 0 ≤ B)
    (a : m*n ≤ r) : m*(B*g*n) ≤ g*B*r := by
  nlinarith [mul_le_mul_of_nonneg_left a (mul_nonneg hg hb)]

theorem shift (p z a : ℝ) :
  (p+a*z)^2 + z^2 - (p^2+z^2) = 2*a*p*z + a^2*z^2 := by ring

theorem quadratic (p z : ℝ) :
  2*p*z ≤ p^2+z^2 ∧ -(p^2+z^2) ≤ 2*p*z := by
  constructor <;> nlinarith [sq_nonneg (p-z),sq_nonneg (p+z)]

#print axioms translation
#print axioms background
#print axioms action
#print axioms kick
#print axioms exchange
#print axioms heat
#print axioms envelope
#print axioms mass
#print axioms shift
#print axioms quadratic
end Pivot
