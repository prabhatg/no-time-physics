import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Exchange
noncomputable section
variable (x y z a c r s t u v k m p A B N M : ℝ)

theorem basis :
    3*B/16*(2*(a+c))^2+M*2*(a+c)*(c-a)+N*(c-a)^2 =
    (3*B/4-2*M+N)*a^2+2*(3*B/4-N)*a*c+(3*B/4+2*M+N)*c^2 := by ring

theorem proj :
    (B*(a+2*c)^2-A*(a-c)^2)/3 =
    (B-A)/3*a^2+2*((2*B+A)/3)*a*c+(4*B-A)/3*c^2 := by ring

theorem detProj :
    (B-A)/3*((4*B-A)/3)-((2*B+A)/3)^2 = -A*B := by ring

theorem solve (h : x*a+y*c=u) (i : y*a+z*c=v) :
    (x*z-y^2)*a=z*u-y*v ∧ (x*z-y^2)*c=x*v-y*u := by
  constructor
  · linear_combination z*h-y*i
  · linear_combination x*i-y*h

theorem delay (h : x*a+y*c=u) (i : y*a+z*c=v) :
    (x*z-y^2)*(c-a)=(x+y)*v-(y+z)*u := by
  linear_combination (x+y)*i-(y+z)*h

theorem reciprocal (h : x*a+y*c=u) (i : y*a+z*c=v)
    (j : x*r+y*s=t) (l : y*r+z*s=p) :
    u*r+v*s=t*a+p*c := by
  linear_combination -r*h-s*i+a*j+c*l

theorem radiation (h : x*a+y*c=1) (i : y*a+z*c=0)
    (j : x*r+y*s=1) (l : y*r+z*s= -1) :
    r= -(c-a) := by
  linarith [reciprocal x y z a c r s 1 1 0 (-1) h i j l]

theorem null_iff (d : x*z-y^2 ≠ 0) (h : x*a+y*c=1) (i : y*a+z*c=2) :
    c=a ↔ 2*x+y-z=0 := by
  have e : (x*z-y^2)*(c-a)=2*x+y-z := by
    linear_combination (x+y)*i-(y+z)*h
  rw [← e, mul_eq_zero, or_iff_right d, sub_eq_zero]

theorem invisible (h : 2*x+y=z) :
    (x+y)*(v+2*t)-(y+z)*(u+t)=(x+y)*v-(y+z)*u := by
  linear_combination t*h

theorem projectorNull :
    2*((B-A)/3)+(2*B+A)/3-(4*B-A)/3=0 := by ring

theorem kgTrace :
    (k+2*z-8*r*z)-(k+m+4*r*z)= -m+(2-12*r)*z := by ring

theorem improved :
    (k+m+4*r*z)*a-(k+2*z-8*r*z)*c =
    (k+m)*a-(k+2*z)*c+4*r*z*(a+2*c) := by ring

theorem kgEnergy (h : u+v=1) (i : x=k+m+z) :
    (x+k+m)*u+z*v=x+(k+m)*(u-v) := by
  rw [i]
  linear_combination (k+m+z)*h

theorem ward (h : u+v=1) (i : x=k+m+z) :
    2*z*v+(x-k-m)*u-z*v=z := by
  linear_combination u*i+z*h

theorem einstein (h : c=1) (i : a+c= -r) :
    a= -1-r ∧ c-a=2+r := by constructor <;> linarith

theorem logTransfer :
    (31*a^2+130*a*c+127*c^2) =
    32*(a+2*c)^2-(a-c)^2 := by ring

theorem logInverse :
    31*(-u+v)^2+130*(-u+v)*u+127*u^2=28*u^2+68*u*v+31*v^2 := by ring

theorem logBlind :
    (34*(u+t)+31*(v+2*t))-(28*(u+t)+34*(v+2*t)) =
    (34*u+31*v)-(28*u+34*v) := by ring

theorem edgeSignal :
    2*(3*t-31*s)+(1+t-65*s)-(1-t-127*s)=8*t := by ring

theorem kineticTwin :
    (a+t)-(c+t)=a-c := by ring

theorem countScale (h : t*s=1) :
    (r*t^4)*(p*s)^4=r*p^4 := by
  calc
    _ = r*p^4*(t*s)^4 := by ring
    _ = _ := by rw [h];ring

theorem mirror (i : a < t) : a < 2*t-a := by linarith

theorem mirrorCos : (2*t-a)-2*t= -a := by ring

theorem edgeNonzero (d : x*z-y^2 ≠ 0)
    (h : x*a+y*c=1) (i : y*a+z*c=2)
    (g : x=3*t-31*s) (j : y=1+t-65*s) (l : z=1-t-127*s)
    (n : t ≠ 0) : c ≠ a := by
  intro eq
  have e := (null_iff x y z a c d h i).mp eq
  apply n
  linarith

theorem boundDetector (g : 0 < m)
    (h : 4*(m*a^2)^2*x ≤ 4*v*2*(3*m)^2*(4*t)*t^4) :
    x*a^4 ≤ 72*v*t^5 := by
  apply le_of_mul_le_mul_left _ (show 0 < 4*m^2 by positivity)
  linarith

theorem zDilation (h : 0 < t) (n : r ≠ 1) :
    t*r ≠ t := by
  intro ht
  apply n
  apply mul_left_cancel₀ (ne_of_gt h)
  simpa using ht
theorem balance (h : 0 < x) (i : 0 < y) (p : ℝ) :
    x * (p * (min x y / x)) = y * (p * (min y x / y)) := by
  rw [min_comm y x]
  field_simp

theorem replica (h : 0 < x) (i : 0 < y) (j : 0 < z) (l : 0 < u) :
    x*y * (min (x*y) (z*u) / (x*y)) =
      z*u * (min (z*u) (x*y) / (z*u)) := by
  rw [min_comm (z*u) (x*y)]
  field_simp

theorem volumeCancels (h : x+y ≠ 0) (i : r ≠ 0) :
    r*x / (r*x+r*y) = x/(x+y) := by
  rw [← mul_add]
  field_simp; ring

theorem shell : (1-(1:ℝ)/2^5)/5 / ((1-(1:ℝ)/2^4)/4) = 62/75 := by norm_num

theorem exponent (h : t*m=1) (i : k^3*t^11=m^6*x^8) :
    k^3=m^17*x^8 := by
  calc
    _ = k^3*(t*m)^11 := by rw [h];ring
    _ = (k^3*t^11)*m^11 := by ring
    _ = _ := by rw [i];ring

theorem independent :
    (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring

theorem additive (h : u=x+y+2*z) (i : z=0) : u=x+y := by linarith

theorem massTrend (h : 0 < m) (i : 0 < t) :
    (t*k)/(t*m)^2=(k/m^2)/t := by field_simp; ring

theorem weightTwin (h : x+y ≠ 0) (i : t ≠ 0) :
    (t*x*a+t*y*b)/(t*x+t*y)=(x*a+y*b)/(x+y) := by
  rw [← mul_add, mul_assoc, mul_assoc t y b, ← mul_add]
  field_simp; ring

theorem susceptibility (h : 0 < r) (j : r < s) :
    2/(2+s)<2/(2+r) := by
  apply (div_lt_div_iff₀ (by linarith) (by linarith)).mpr
  linarith
end
end Exchange
#print axioms Exchange.basis
#print axioms Exchange.proj
#print axioms Exchange.detProj
#print axioms Exchange.solve
#print axioms Exchange.delay
#print axioms Exchange.reciprocal
#print axioms Exchange.radiation
#print axioms Exchange.null_iff
#print axioms Exchange.invisible
#print axioms Exchange.projectorNull
#print axioms Exchange.kgTrace
#print axioms Exchange.improved
#print axioms Exchange.kgEnergy
#print axioms Exchange.ward
#print axioms Exchange.einstein
#print axioms Exchange.logTransfer
#print axioms Exchange.logInverse
#print axioms Exchange.logBlind
#print axioms Exchange.edgeSignal
#print axioms Exchange.kineticTwin
#print axioms Exchange.countScale
#print axioms Exchange.mirror
#print axioms Exchange.mirrorCos
#print axioms Exchange.edgeNonzero
#print axioms Exchange.boundDetector
#print axioms Exchange.zDilation
#print axioms Exchange.balance
#print axioms Exchange.replica
#print axioms Exchange.volumeCancels
#print axioms Exchange.shell
#print axioms Exchange.exponent
#print axioms Exchange.independent
#print axioms Exchange.additive
#print axioms Exchange.massTrend
#print axioms Exchange.weightTwin
#print axioms Exchange.susceptibility

namespace Exchange
noncomputable section
variable (u v a b x y : ℝ)

/-- A common geometry weight cancels in conditional cell odds. -/
theorem pairedOdds (hu : u ≠ 0) (hv : v ≠ 0) (hb : b ≠ 0) :
    (u * a / v) / (u * b / v) = a / b := by field_simp; ring

/-- Without equal base weights the before/after odds ratio still cancels them. -/
theorem interventionOdds (hu : u ≠ 0) (hv : v ≠ 0) (hb : b ≠ 0) :
    ((u * a) / (v * b)) / (u / v) = a / b := by field_simp; ring

theorem treeCopies (n : ℕ) (ha : a*a = 1/4) (hb : b*b = 1/6) :
    (a/b)^(2*n) = (3/2 : ℝ)^n := by
  rw [pow_mul, div_pow, sq, sq, ha, hb]
  norm_num

/-- x and y are total nonforest weights before and after a field is added. -/
theorem forestLower (hu : 0 < u) (hy : 0 ≤ y) (h : 2*y ≤ x) :
    2*u / (2*u+x) ≤ u / (u+y) := by
  apply (div_le_div_iff₀ (by linarith) (by linarith)).mpr
  nlinarith [mul_le_mul_of_nonneg_left h hu.le]

theorem commonHeating (hu : u ≠ 0) (hv : v ≠ 0) (h : x*v = y*u) :
    a * (x/u) = a * (y/v) := by rw [(div_eq_div_iff hu hv).mpr h]
end
end Exchange
#print axioms Exchange.pairedOdds
#print axioms Exchange.interventionOdds
#print axioms Exchange.treeCopies
#print axioms Exchange.forestLower
#print axioms Exchange.commonHeating
