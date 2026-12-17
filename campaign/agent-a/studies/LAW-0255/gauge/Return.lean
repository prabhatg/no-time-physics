import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace HardLine
theorem curvature (y p g k : ℝ) (h : g = -k*p) :
   32*p*(g+y^3*(1-y^4)/4) - 8*y^3*(1-y^4)*p = -32*k*p^2 := by
  rw [h];ring
theorem edge (x y u v a : ℝ) :
   a*(x-y)*(u-v)+u*a*(y-x)+v*a*(x-y)=0 := by ring
theorem eom (y p L c H e : ℝ) :
  32*p^2+32*y*(L+y^3*(1-y^4)/4+c*y^3*e-3*H*p) =
  32*p^2+32*y*L+8*y^4*(1-y^4)+32*c*y^4*e-3*H*(32*y*p) := by ring
theorem pulseStress (a b K D w m h : ℝ) :
  4*(1-2*a+b)-2*K+2*D+(2*K-2*D+8*(a-b)+w-3*h*m) =
  4*(1-b)+w-3*h*m := by ring
theorem stressSign (y : ℝ) (h : 1 < y^8) :
  4*(1-y^8)<0 := by linarith
theorem inactive (b a h : ℝ) (g : b≤0.8) (p : -0.1≤a) (t : h≤0.1) :
  0.6≤4*(1-b)+a-h := by linarith
theorem kinetic (K D U R : ℝ) :
   4*(U+K+D+R)-(4*U-2*K+2*D)=6*K+2*D+4*R := by ring
theorem em (E B L v u J r : ℝ) :
  E*(L-u*r-v*B-J)+B*r=E*L+(B-u*E)*r-v*E*B-J*E := by ring
theorem rate (r s e b u : ℝ) (hr : 0<r) (hu : u^2≤r*(r+2*s)) :
    -2*u*e*b-2*s*e^2 ≤ r*(e^2+b^2) := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith [sq_nonneg (u*e+r*b),mul_le_mul_of_nonneg_right hu (sq_nonneg e)]
theorem logGate (e work S t : ℝ) (h : e+work≤S) (g : t>S) :
  work<t-e := by linarith
theorem hold (r v t : ℝ) (h : 0≤r) (g : v≤t) :
  r*v≤r*t := mul_le_mul_of_nonneg_left g h
#print axioms curvature
#print axioms edge
#print axioms eom
#print axioms pulseStress
#print axioms stressSign
#print axioms inactive
#print axioms kinetic
#print axioms em
#print axioms rate
#print axioms logGate
#print axioms hold
end HardLine
