import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
namespace Anomaly

-- The angle is a point on the unit circle, not an unwrapped coordinate.
theorem oneWall (x y k : ℝ) (hc : x^2+y^2=1) (hk : 0 < k)
    (h : k*(1-x) = 0) : x=1 ∧ y=0 := by
  have l := (mul_eq_zero.mp h).resolve_left hk.ne'
  constructor <;> nlinarith
theorem frozenRadius (x y k : ℝ) (hc : x^2+y^2=1) (hk : 0 < k)
    (h : (k*(1-x))^2 = 0) : x=1 ∧ y=0 :=
  oneWall x y k hc hk (by nlinarith)
theorem sameValley (u v a b l : ℝ) (h : l*u+a*v^2+b*v^4=1) :
    (1-l*u-a*v^2-b*v^4)^2=0 := by
  rw [show 1-l*u-a*v^2-b*v^4=0 by linarith];norm_num
theorem radialUnique (r s q b l : ℝ) (hr : 0<r) (hs : 0<s)
    (hq : 0≤q) (hb : 0<b)
    (u : l*r+q*r^2+b*r^4=1) (v : l*s+q*s^2+b*s^4=1) : r=s := by
  have h : (r-s)*(1+q*r*s+b*r*s*(r^2+r*s+s^2))=0 := by
    linear_combination s*u-r*v
  have h1 : 0 < 1+q*r*s+b*r*s*(r^2+r*s+s^2) := by positivity
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right h1.ne')
theorem valleyTangent (fx fy : ℝ) :
    2*fx^2*fy^2+2*fy^2*fx^2-4*fx*fy*fx*fy=0 := by ring
theorem projection (a b x y : ℝ) (hc : x^2+y^2=1) :
    (a*x+b*y)^2+(b*x-a*y)^2=a^2+b^2 := by
  linear_combination (a^2+b^2)*hc
theorem radius (a b c s : ℝ) (h : c^2+s^2=1) :
    (b+a*c)^2+(a*s)^2=(a+b)^2-2*a*b*(1-c) := by
  linear_combination a^2*h
theorem pressure (a b c r : ℝ)
    (h : r^2=(a+b)^2-2*a*b*(1-c)) :
    (a+b-r)*(a+b+r)=2*a*b*(1-c) := by linarith
theorem single (a r : ℝ) (ha : 0≤a) (hr : 0≤r) (h : r^2=a^2) :
    a-r=0 := by nlinarith
theorem equalPressure (x f m c : ℝ) (u : m^2*f^2=2*x) :
    2*x-2*x*c=m^2*f^2*(1-c) := by rw [u]; ring
theorem pin (x y z w : ℝ) (eqn : z^2=x^2+y^2) (k : w*z=x)
     : w^2*z^2=z^2-y^2 := by rw [← mul_pow,k]; linarith
theorem criticalRate (r f x h y : ℝ) (hx : x>0)
    (u : r^2*x^3=h^2*y^2*f^2) : r^2>1 ↔ h^2*y^2*f^2>x^3 := by
  rw [← u]; exact (lt_mul_iff_one_lt_left (by positivity : 0<x^3)).symm
theorem energy (v x y s c g xp yp : ℝ) :
    v*(x*c-y*s-g*v)-xp*s-x*c*v-yp*c-y*s*(-v) =
    -g*v^2-xp*s-yp*c := by ring
theorem entropy (b d t g : ℝ) :
    (-3*d-g*d)+(-(4*b-t)+g*d)= -3*d-4*b+t := by ring
theorem radialScale (p c l r m : ℝ) (h : l*r^8=p*c*m^4) :
    (8*l*r^8-p^2*c*m^4)=(8-p)*l*r^8 := by rw [show p^2*c*m^4=p*(l*r^8) by rw[h];ring];ring
theorem radiation (c r : ℝ) (h : c^2*r=2) :
    2*(1+r)=(2+c^2)*r := by linarith
theorem rateSplit (x y a : ℝ) (e : y=a*x) :
    (1+a)*x=x+y := by linarith
theorem stiffness (X Y p q u v : ℝ) (h : u^2+v^2=1) :
    (p*u+q*v)^2+(p*v-q*u)^2+X*Y=p^2+q^2+X*Y := by
  linear_combination (p^2+q^2)*h
theorem matching (m f a : ℝ) (p : m^2*f^2=a) (t : ℝ) (h : t≠0) :
    (m/t)^2*(f*t)^2=a := by rw [←p]; field_simp; ring
theorem chordCost (a b c d : ℝ) (u : a^2+b^2=1) (v : c^2+d^2=1) :
    (1-a)+(1-c)-(1-(a*c+b*d))/2 =
    ((a+c-2)^2+(b+d)^2)/4 := by
  linear_combination -u/4-v/4
theorem adjacentVacuum (x a b c d : ℝ)
    (u : a^2+b^2=1) (v : c^2+d^2=1) (h : x=a*c+b*d)
    (j : x≤1) (k : 1-(a+c)/2 ≤ (1-x)/8) : x=1 := by
  have e := chordCost a b c d u v
  nlinarith [sq_nonneg (a+c-2),sq_nonneg (b+d)]
theorem heatRadius (a b y c s : ℝ) (h : c^2+s^2=1) :
    (a+b*c)^2+(y+b*s)^2=a^2+b^2+y^2+2*b*(a*c+y*s) := by
  linear_combination b^2*h
theorem interior (a y w c s : ℝ) (h : c^2+s^2=1)
    (t : a^2+y^2=w^2) (p : w>0) :
    a*c+y*s ≤ w := by
  nlinarith [projection a y c s h,sq_nonneg (y*c-a*s)]
theorem kineticPath (v f d k : ℝ) :
    v^2+(f*d*k/2)^2=v^2+f^2*d^2*k^2/4 := by ring
theorem unequalAngles (x a b : ℝ) (p : a>0) (q : b>0)
    (h : (a+b)*x=a) : x>0 ∧ x<1 := by
  constructor
  · by_contra! h1
    nlinarith
  · by_contra! h1
    nlinarith
theorem inverseHeat (a b q : ℝ) (p : a>0) (r : b>0)
    (g : (a-b)*q ≥ 0) : 0 ≤ q*(1/b-1/a) := by
  field_simp
  exact div_nonneg (by linarith) (by positivity)
theorem energyExchange (x y q : ℝ) : (x-q)+(y+q)=x+y := by ring
end Anomaly
#print axioms Anomaly.oneWall
#print axioms Anomaly.frozenRadius
#print axioms Anomaly.sameValley
#print axioms Anomaly.radialUnique
#print axioms Anomaly.valleyTangent
#print axioms Anomaly.projection
#print axioms Anomaly.radius
#print axioms Anomaly.pressure
#print axioms Anomaly.single
#print axioms Anomaly.equalPressure
#print axioms Anomaly.pin
#print axioms Anomaly.criticalRate
#print axioms Anomaly.energy
#print axioms Anomaly.entropy
#print axioms Anomaly.radialScale
#print axioms Anomaly.radiation
#print axioms Anomaly.rateSplit
#print axioms Anomaly.stiffness
#print axioms Anomaly.matching
#print axioms Anomaly.chordCost
#print axioms Anomaly.adjacentVacuum
#print axioms Anomaly.heatRadius
#print axioms Anomaly.interior
#print axioms Anomaly.kineticPath
#print axioms Anomaly.unequalAngles
#print axioms Anomaly.inverseHeat
#print axioms Anomaly.energyExchange
