import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
namespace Deck

theorem flipOdd (x y z : ℝ) :
  x*y*z + (-x)*(-y)*(-z) = 0 := by ring

theorem triple (x y z a b c : ℝ) :
    (1+a*x)*(1+b*y)*(1+c*z)+(1-a*x)*(1-b*y)*(1-c*z)=
    2*(1+a*b*x*y+a*c*x*z+b*c*y*z) := by ring

theorem pair (x y : ℝ) :
    (1+x)*(1+y)+(1-x)*(1-y)=2*(1+x*y) := by ring

theorem quad (x y z t : ℝ) :
    (1+x)*(1+y)*(1+z)*(1+t)+(1-x)*(1-y)*(1-z)*(1-t)=
    2*(1+x*y+x*z+x*t+y*z+y*t+z*t+x*y*z*t) := by ring

theorem cone (x y s t r : ℝ)
    (b : -(t-s) ≤ x-y) (c : x-y ≤ t-s)
    (d : -(s+r) ≤ y) (e : y ≤ s+r) :
    -(t+r) ≤ x ∧ x ≤ t+r := by constructor <;> linarith

theorem factor (x y : ℝ) : x^3-y^3=(x-y)*(x^2+x*y+y^2) := by ring

theorem truncation (x v w a : ℝ) :
    x^2 - (a^2*v^2 + 2*a^4*v*w) =
    (x-a*v)^2 + 2*a*v*(x-a*v-a^3*w) := by ring

theorem quarticGap (a s b u v : ℝ) (k : 0<a)
    (lo : b-s≥1/8388608000) (r1 : u≤s*a^4+3*a^6)
    (r2 : b*a^4-3*a^6≤v) :
    v-u≥a^4/8388608000-6*a^6 := by
  have h := mul_le_mul_of_nonneg_right lo (pow_nonneg k.le 4)
  linarith

theorem trace (rho q n dd : ℝ)
    (h : rho-3*q=4*(1-n)-16*dd) :
    3*q=rho-4+4*n+16*dd := by linarith

theorem firstSign (a p n q : ℝ) (ha : a=1/1000000)
    (eq : 3*p=4*n+16*q) (lo : q≥a^4/8388608000-6*a^6)
    (tail : n≥ -2*a^8) :
    p>0 := by
  rw [ha] at lo tail
  linarith

theorem ambiguity (x y guess : ℝ) (h : x-y>0.317) :
    x-guess>0.1585 ∨ guess-y>0.1585 := by
  by_cases k : x-guess>0.1585
  · exact Or.inl k
  · right; linarith
#print axioms flipOdd
#print axioms triple
#print axioms pair
#print axioms quad
#print axioms cone
#print axioms factor
#print axioms truncation
#print axioms quarticGap
#print axioms trace
#print axioms firstSign
#print axioms ambiguity
end Deck
