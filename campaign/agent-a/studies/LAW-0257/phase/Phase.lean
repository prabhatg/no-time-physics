import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Phase
theorem covariance (a b c d : ℝ) :
  ((-a)*(-c)+(-b)*(-d),(-b)*(-c)-(-a)*(-d))=(a*c+b*d,b*c-a*d) := by
  apply Prod.ext <;> simp
theorem rotation (a b c d s t : ℝ) (h : s^2+t^2=1) :
  (a*s-b*t)*(c*s-d*t)+(a*t+b*s)*(c*t+d*s)=a*c+b*d := by
  linear_combination (a*c+b*d)*h
theorem triad (a b c : ℝ) : (-a)*(-b)*(-c)= -(a*b*c) := by ring
theorem translate (s t : ℝ) (a : s^2=1) (b : t^2=1) :
  s*t*(s*t)=1 := by linear_combination t^2*a+b
theorem energyOdd (q : ℝ) :
  (1-(1/10+q)^4)^2-(1-(1/10-q)^4)^2 =
  2*((-8/1000+8/10000000)*q+(-8/10+56/100000)*q^3+56/1000*q^5+8/10*q^7) := by ring
theorem energyMean (p f g L : ℝ) :
  -32*p*f-32*p*L+32*p*(L+f-g*p) = -32*g*p^2 := by ring
theorem traceMean (p f g L : ℝ) :
  -128*p*f-64*p*L-64*p*(L+f-g*p) = -192*p*f-128*p*L+64*g*p^2 := by ring
theorem oddProduct (p v q e o : ℝ) :
  (p+v)^2*(e+o)-(p-v)^2*(e-o)-2*p^2*q =
  2*((p^2+v^2)*o+2*p*v*e-p^2*q) := by ring
theorem score (a b x : ℝ) (h : b-a>1/5) (t : x-a≤1/10) :
  b-x>1/10 := by linarith
theorem pressureGap (a b e f : ℝ) (v : a=e-3*b) (u : a-e=f) (h : f>0) :
    b<0 := by linarith
#print axioms covariance
#print axioms rotation
#print axioms triad
#print axioms translate
#print axioms energyOdd
#print axioms energyMean
#print axioms traceMean
#print axioms oddProduct
#print axioms score
#print axioms pressureGap
end Phase
