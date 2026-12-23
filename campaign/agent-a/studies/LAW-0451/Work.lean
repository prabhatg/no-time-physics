import Mathlib

namespace L451

theorem varianceStep (x y : ℝ) :
    2*x*y ≤ x^2+y^2 := by nlinarith [sq_nonneg (x-y)]

theorem lengthBound (a b r : ℝ) (hr : 0 < r) :
    2*a*b ≤ a^2*r+b^2/r := by
  field_simp
  apply (le_div_iff₀ hr).mpr
  nlinarith [sq_nonneg (a*r-b)]

theorem radialMinimum (a r s : ℝ) (hr : 0 < r) :
    a*r+a*s^2/r-2*a*s=a*(r-s)^2/r := by
  field_simp; ring

theorem derrick (a b r : ℝ) (hr : 0 < r) (h : a*r^2=b) :
    a*r+b/r=2*a*r := by
  rw [← h]
  field_simp; ring

theorem topological (x y : ℝ) : 2*|x*y| ≤ x^2+y^2 := by
  rw [abs_mul]
  nlinarith [sq_nonneg (|x|-|y|), sq_abs x, sq_abs y]

theorem addSectors (x y a b : ℝ) :
    (x^2+y^2)*(a^2+b^2)-(x*a+y*b)^2=(x*b-y*a)^2 := by ring

theorem cone (x y : ℝ) :
    (x^2-y^2)^2+(2*x*y)^2=(x^2+y^2)^2 := by ring

theorem chiral (a v : ℝ) (h : a^2+v^2=1) (c : v^2=1) :
    a=0 := by nlinarith

theorem convex (a : ℝ) (h : a^2 ≤ 1) : 1 ≤ 2-a^2 := by linarith

theorem screened (g a b : ℝ) (x : 0 ≤ g) (y : 0 ≤ a) (z : 0 ≤ b)
    (h : g+a+b=0) : g=0 ∧ a=0 ∧ b=0 := by
  constructor <;> [linarith; constructor <;> linarith]

theorem clockFall (w a : ℝ) (h : w+a=0) (eq : w=a) : a=0 := by linarith

theorem energyTime (h1 h2 a : ℝ) (delta : h2^2-h1^2=4*a) :
    (h2-h1)*(h2+h1)=4*a := by nlinarith

theorem weight (a b c d : ℝ) (h : a+b=c+d) :
    a-c=d-b := by linarith

theorem harmonic (a b x p e : ℝ) (h : x*p^2+(a*x+b)^2=e*x) :
    2*(x*p^2+b^2-a^2*x^2)=(2*e-4*a*b)*x-4*a^2*x^2 := by
  linear_combination 2*h

theorem redshift (c a b : ℝ) (ha : 0<a) (hb : 0<b) (h : b*(c+1)= -2*a) :
    c < -1 := by
  by_contra! hc
  nlinarith [mul_nonneg hb.le (show 0 ≤ c+1 by linarith)]

theorem family (x y n : ℝ) (hx : 0≤x) (hn : 1≤n) :
    x+n^2*y ≤ n^2*(x+y) := by
  nlinarith [mul_nonneg hx (show 0 ≤ n^2-1 by nlinarith)]

theorem cubicMinus (m b : ℝ) :
    (-m)^3+b*m*(-m)^2-(m^2+1)*(-m)-b*m*(m^2-1)=m*(1+b) := by ring

theorem cubicPlus (m b : ℝ) :
    m^3+b*m*m^2-(m^2+1)*m-b*m*(m^2-1)=m*(b-1) := by ring

theorem rival : (1:ℝ) - (2*(1/4)*(3/5)^2)/(1+(1/4)*(1-3/5))=46/55 := by norm_num

theorem margin (d : ℝ) (h : |d| ≤ 1/50) :
    (1-46/55)/2-d > 3/50 := by
  have a := (abs_le.mp h).2
  linarith

end L451

#print axioms L451.varianceStep
#print axioms L451.lengthBound
#print axioms L451.radialMinimum
#print axioms L451.derrick
#print axioms L451.topological
#print axioms L451.addSectors
#print axioms L451.cone
#print axioms L451.chiral
#print axioms L451.convex
#print axioms L451.screened
#print axioms L451.clockFall
#print axioms L451.energyTime
#print axioms L451.weight
#print axioms L451.harmonic
#print axioms L451.redshift
#print axioms L451.family
#print axioms L451.cubicMinus
#print axioms L451.cubicPlus
#print axioms L451.rival
#print axioms L451.margin
