import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Portal

theorem conservation (x y s : ℝ) : (x+s)+(y-s)=x+y := by ring

theorem weakConversion (a c d : ℝ) (ha : a ≠ 0) :
    a*c+(-a)*d=0 ↔ c=d := by
  rw [show a*c+(-a)*d=a*(c-d) by ring, mul_eq_zero, or_iff_right ha, sub_eq_zero]

theorem cp (c s u v : ℝ) :
    ((c-s*v)^2+(s*u)^2)-((c+s*v)^2+(s*u)^2) = -4*c*s*v := by ring

theorem conservationCP (c s u v : ℝ) (h : c^2+s^2=1) (g : u^2+v^2=1) :
    ((c-s*v)^2+(s*u)^2)+((c*u)^2+(s+c*v)^2)=2 := by
  linear_combination (c^2+s^2)*g+2*h

theorem rate (m t b K : ℝ) :
   m^2+b*(8*(m*K+3*t)-2*m*K)=m^2+b*(6*m*K+24*t) := by ring

theorem inverseCap (p n y q : ℝ) (e : p=n+y) (n0 : 0 ≤ n)
    (y0 : 0 ≤ y) :
    q^2*y^2 ≤ q^2*p^2 := by
  rw [e]
  exact mul_le_mul_of_nonneg_left (by nlinarith) (sq_nonneg q)

theorem survival (p n y e : ℝ) (eq : p=n+y) :
    y*(-(p*n-e^2)) = -y*p*n + y*e^2 ∧ p*y=p^2-p*n := by
  rw [eq]
  constructor <;> ring

#print axioms conservation
#print axioms weakConversion
#print axioms cp
#print axioms conservationCP
#print axioms rate
#print axioms inverseCap
#print axioms survival
end Portal
