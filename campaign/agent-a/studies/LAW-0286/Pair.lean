import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Pair

-- Complementary ordered-pair components, a,b denote orientation sums.
theorem pairNorm (a b c : ℝ) :
    2*c*a*b=c/2*((a+b)^2-(a-b)^2) := by ring

theorem changeBasis (a b : ℝ) : (a+b)+(a-b)=2*a ∧ (a+b)-(a-b)=2*b := by
  constructor <;> ring

theorem strain (a b d r s t : ℝ) :
    8*((2*a-2*r)*(2*a+2*r)+(2*b-2*s)*(2*b+2*s)+(2*d-2*t)*(2*d+2*t)) =
    32*((a^2+b^2+d^2)-(r^2+s^2+t^2)) := by ring

theorem diagonalRule (a b o : ℝ) (h : a+2*b=2*o) :
    a-b=3*a/2-o := by linarith

theorem minor (a b u v : ℝ) :
    (a^2-b^2)*(2*u*v)-(u^2-v^2)*(2*a*b)=2*(a*v-b*u)*(a*u+b*v) := by ring

theorem rowSquare (a b : ℝ) :
    (a^2-b^2)^2+(2*a*b)^2=(a^2+b^2)^2 := by ring

theorem cb (a b c d e f : ℝ) :
    (a^2+b^2+c^2)*(d^2+e^2+f^2)-(a*d+b*e+c*f)^2 =
    (a*e-b*d)^2+(a*f-c*d)^2+(b*f-c*e)^2 := by ring

theorem trace (x y z : ℝ) (h : x+y+z=1) :
    (1-x)^2+(1-y)^2+(1-z)^2 = 1+x^2+y^2+z^2 := by linarith

theorem threeMinors (a b c : ℝ) :
    (2*a*b*c)^2+(2*b*c*a)^2+(2*c*a*b)^2=12*a^2*b^2*c^2 := by ring

theorem shiftDet (a b c S p : ℝ) (tr : a+b=1+S) (det : a*b-c^2=12*p) :
    (3*a/2-1)*(3*b/2-1)-(3*c/2)^2 = 27*p-(1+3*S)/2 := by linarith

theorem productGap (x y z : ℝ) (h : x+y+z=1) :
    4*(1-27*x*y*z)=(1-3*z)^2*(4-3*z)+27*z*(x-y)^2 := by
  rw [show y=1-x-z by linarith]
  ring

theorem productLimit (x y z : ℝ) (hx : 0≤x) (hy : 0≤y) (hz : 0≤z) (h : x+y+z=1) :
    27*x*y*z ≤ 1 := by
  have ha : 0≤4-3*z := by linarith
  have hb := mul_nonneg (sq_nonneg (1-3*z)) ha
  have hc := mul_nonneg hz (sq_nonneg (x-y))
  linarith [productGap x y z h]

theorem sumGap (x y z : ℝ) (h : x+y+z=1) :
    3*(x^2+y^2+z^2)-1=(x-y)^2+(y-z)^2+(z-x)^2 := by
  rw [show z=1-x-y by linarith]
  ring

theorem tt (x y z : ℝ) (hx : 0≤x) (hy : 0≤y) (hz : 0≤z) (h : x+y+z=1)
    (hn : x≠y ∨ y≠z) : 27*x*y*z-(1+3*(x^2+y^2+z^2))/2 < 0 := by
  have a := productLimit x y z hx hy hz h
  have b := sumGap x y z h
  have c := sq_nonneg (z-x)
  rcases hn with e|e
  · linarith [sq_pos_of_ne_zero (sub_ne_zero.mpr e),sq_nonneg (y-z)]
  · linarith [sq_pos_of_ne_zero (sub_ne_zero.mpr e),sq_nonneg (x-y)]

theorem nullPair (a b c : ℝ) (t : a+b=0) (d : a*b-c^2=0) :
    a=0 ∧ b=0 ∧ c=0 := by
  rw [show b= -a by linarith] at d ⊢
  have ha : a=0 := by nlinarith [sq_nonneg a, sq_nonneg c]
  rw [ha] at d ⊢
  exact ⟨rfl,neg_zero,by nlinarith⟩

theorem axisRepair (e t : ℝ) (c : ℝ) (hc : 0<c) :
    0≤2*c*e^2 ∧ -c*t^2≤0 := by
  constructor
  · positivity
  · nlinarith [mul_nonneg hc.le (sq_nonneg t)]

theorem singletonObstacle (f : Fin 4 → Fin 4)
    (h : ∀ i j : Fin 4, i≠j → f i≠i ∧ f i≠j) : False := by
  have a := (h 0 1 (by decide)).1
  have b := h 0 (f 0) (Ne.symm a)
  exact b.2 rfl

theorem classPairs (a b c d e f : ℕ) (A : a+b+c=2) (B : a+d+e=2)
    (C : b+d+f=2) (D : c+e+f=2) : a=f ∧ b=e ∧ c=d := by omega

theorem populations (x y z : ℕ) (h : x+2*y+4*z=4) :
    (x=4 ∧ y=0 ∧ z=0) ∨ (x=2 ∧ y=1 ∧ z=0) ∨
    (x=0 ∧ y=2 ∧ z=0) ∨ (x=0 ∧ y=0 ∧ z=1) := by omega

theorem commonLift (a b n : ℕ) (ha : a≤1) (hb : b≤1)
    (sat : a+b+2*n=4) : a=b := by omega

theorem cancel : (-16:ℤ)+16+16-16=0 := by decide
theorem quartic :
    (49828331520*16*1326 + 6228541440*16*2106 - 16986931200*4*276 +
      1868562432*408 : ℚ)/(75*68319313920)=117647488/482625 := by norm_num
theorem margin (p a k err rem : ℝ) (hp : err < p) (ha : 0≤a)
    (hr : -err ≤ rem) : 0 < p + a*k^4 + rem := by
  linarith [mul_nonneg ha (show 0≤k^4 by positivity)]

theorem separateClock (r t : ℝ) : (2*r)*(t/2)=r*t := by ring
theorem separateRod (n l : ℝ) : (3*n)*(l/3)=n*l := by ring
#print axioms pairNorm
#print axioms changeBasis
#print axioms strain
#print axioms diagonalRule
#print axioms minor
#print axioms rowSquare
#print axioms cb
#print axioms trace
#print axioms threeMinors
#print axioms shiftDet
#print axioms productGap
#print axioms productLimit
#print axioms sumGap
#print axioms tt
#print axioms nullPair
#print axioms axisRepair
#print axioms singletonObstacle
#print axioms classPairs
#print axioms populations
#print axioms commonLift
#print axioms cancel
#print axioms quartic
#print axioms margin
#print axioms separateClock
#print axioms separateRod
end Pair
