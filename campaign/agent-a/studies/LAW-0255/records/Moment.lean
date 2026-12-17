import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Moment
theorem monitor (a b d e f g c t : ℝ) :
 ((a+d+c+t)-(a+e-c-t)-(b+d-c-t)+(b+e+c+t))/4 -
 ((a+f+c)-(a+g-c)-(b+f-c)+(b+g+c))/4 = t := by ring

theorem monitorBypass (a b k p m : ℝ) :
 (a+m+k*b+k*(p-b))-(a+m)=k*p := by ring

theorem phaseWrap (r m x y z w p : ℝ) :
 ((r+2*p*x)-(m+2*p*y)-(m+2*p*z)+(r+2*p*w))/4 =
 (r-m)/2+p/2*(x-y-z+w) := by ring

theorem compareShells (a b : ℝ) :
  ((a+b)^2-a^2) - (a^2-(a-b)^2)=2*b^2 := by ring

theorem deficit (a b M u v : ℝ)
  (hm : M-a^2=u-v)
  (hu : (a+b)^2-a^2≤u) (hv : v≤a^2-(a-b)^2) :
  2*b^2≤M-a^2 := by nlinarith

theorem exactDisk (a b M : ℝ) (h : 2*b^2≤M-a^2) (e : M=a^2) :
  b=0 := by nlinarith [sq_nonneg b]

theorem fraction (a b M : ℝ) (ha : 0<a) (h : 2*b^2≤M-a^2)
  (e : M≤1.01663*a^2) : 2*b≤0.183*a := by
  by_contra! hbad
  nlinarith [mul_pos (show 0<2*b-0.183*a by linarith) (show 0<2*b+0.183*a by linarith)]

theorem translate (M A x y : ℝ) (ha : 0≤A) :
    M≤M+2*A*(x^2+y^2) := by nlinarith [mul_nonneg ha (add_nonneg (sq_nonneg x) (sq_nonneg y))]

theorem stadiumArea (p : ℝ) :
  p*(4/5:ℝ)^2+2*(4/5)*(9*p/40)=p := by ring
theorem sectorSquare (x y : ℝ) :
   (1+x)^2+(1-x)^2=2+2*x^2 ∧ (1+y)^2-(1-y)^2=4*y := by constructor <;> ring

theorem shiftKills (c s u v : ℝ)
 (hu : u=c*u-s*v) (hv : v=s*u+c*v) :
 ((1-c)^2+s^2)*u=0 ∧ ((1-c)^2+s^2)*v=0 := by
  constructor
  · linear_combination (1-c)*hu - s*hv
  · linear_combination s*hu + (1-c)*hv

theorem sqrtRemainder (y x : ℝ) (h : y^2=1+x) :
  2*(1+x/2-y)*(1+y)^2=x^2 := by
  rw [show x=y^2-1 by linarith]
  ring
theorem lengthRise (a b c M : ℝ) (h : b^2=a^2+c) (h1 : a≤b)
    (h2 : a+b≤2*M) : c≤2*M*(b-a) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h2) (sub_nonneg.mpr h1)]
theorem perimeter (a b : ℝ) (ha : a≤1.003823) (hb : 1.047333≤b) :
    1.0433*a < b := by linarith
theorem positiveWait (b : ℝ) (h : b≤1.05951) :
    0.06049≤1.12-b := by linarith
theorem duration (a b w : ℝ) : a+w=b+(a+w-b) := by ring
#print axioms monitor
#print axioms monitorBypass
#print axioms phaseWrap
#print axioms compareShells
#print axioms deficit
#print axioms exactDisk
#print axioms fraction
#print axioms translate
#print axioms stadiumArea
#print axioms sectorSquare
#print axioms shiftKills
#print axioms sqrtRemainder
#print axioms lengthRise
#print axioms perimeter
#print axioms positiveWait
#print axioms duration
end Moment
