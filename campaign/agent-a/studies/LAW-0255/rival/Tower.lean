import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Tower
theorem square (X y d r s : ℝ) (h : s = d*y) :
    r^2*(X-s)^2 = r^2*X^2-2*r^2*d*X*y+r^2*d^2*y^2 := by rw [h];ring
theorem finite (u C S r : ℝ) :
    2*C*(u-r*S)+2*S*(r*C)=2*C*u := by ring
theorem pressure (a b c d : ℝ) :
    b*d-a*c = -(a*c-b*d) := by ring
theorem energy (y p g Y : ℝ) :
    32*p*(y^3*((1-y^4)/4-g*Y))-8*(1-y^4)*y^3*p+
    32*g*Y*(y^3*p-Y)+32*g*Y^2=0 := by ring
theorem storage (p u C S r w : ℝ) :
    -32*p*u*w*C+16*w*(2*C*(u*p-r*S)+2*S*(r*C))=0 := by ring
theorem cold (B R : ℝ) (h : 0≤R) : B+R≤(B+R)-3*(-R) := by linarith
theorem sign (g Y : ℝ) (h : 0≤g) : 0≤32*g*Y^2 := by positivity
theorem echo (c s X Y : ℝ) (h : c^2+s^2=1) :
    (c*X-s*Y)^2+(s*X+c*Y)^2=X^2+Y^2 := by
    linear_combination (X^2+Y^2)*h
theorem field_shift (C f1 f2 : ℝ) : C+f2-f1=f2-(f1-C) := by ring
theorem no_radiation (B M : ℝ) (hb : 0 < B) (hm : 0 ≤ M) :
   -M < (B+M)/3 := by linarith
theorem boost (q r p : ℝ) :
   (r+q^2*p)-(p+q^2*r)-2*(1-q^2)*p=(1-q^2)*(r-3*p) := by ring
theorem dispersion (a b q : ℝ) (h : q^2=1-b^2) :
   (a*q)^2+(a*b)^2=a^2 := by linear_combination a^2*h
theorem shifted (sr s g L : ℝ) (h : sr=s+L) :
  (s^2+1)*sr+g*L*s=s^3+L*s^2+(1+g*L)*s+L := by rw [h];ring
theorem staticCost (x y z : ℝ) (h : x=y+z) :
    x^2-2*x*y+y^2=z^2 := by rw [h];ring
theorem massShift (m g : ℝ) (hp : 0 < g) (hh : m=1+g) :
    1 < m := by linarith
#print axioms square
#print axioms finite
#print axioms pressure
#print axioms energy
#print axioms storage
#print axioms cold
#print axioms sign
#print axioms echo
#print axioms field_shift
#print axioms no_radiation
#print axioms boost
#print axioms dispersion
#print axioms shifted
#print axioms staticCost
#print axioms massShift
end Tower
