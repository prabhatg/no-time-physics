import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Traffic
-- Kinematic cut for massless legs p,q and c=cos(opening angle).
theorem product (p q c M : ℝ) (hp : 0<p) (hq : 0<q) (hc : -1≤c)
    (mass : M ≤ 2*p*q*(1-c)) : M ≤ 4*p*q := by
  linear_combination mass + 2*p*q*hc

theorem atMostOne (p q : ℝ) (hp : 0<p) (h : 1≤4*p*q)
    (lo : p≤1/5) : 1/5<q := by
  by_contra! bad
  nlinarith [mul_le_mul_of_nonneg_left bad hp.le]

-- q is the hard partner. A two-radial event must pay at least
-- the same price for a soft daughter on top of the two rest masses.
theorem singleCost (p q : ℝ) (hp : 0<p) (lo : p≤1/5) (cut : 1≤4*p*q) :
    29/20 ≤ p+q := by
  apply le_of_mul_le_mul_left _ hp
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (show 0≤5/4-p by linarith)]

theorem doubleCost (p q : ℝ) (hp : 0<p) (lo : p≤1/5) (cut : 4≤4*p*q) :
    2+29/20 ≤ p+q := by
  apply le_of_mul_le_mul_left _ hp
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (show 0≤5-p by linarith)]

-- Signed event extents F (one radial) and G (two radial).
-- j and a are drops, s is the increase of soft angular count.
theorem extents (j a F G : ℝ) (rad : j=F+2*G) (ang : a= -2*F-2*G) :
    2*G=2*j+a ∧ F= -j-a := by constructor <;> linarith

theorem invariant (j a F : ℝ) (rad : j=F) (ang : a= -2*F) :
    2*j+a=0 := by linarith

theorem gross (j a D I P B s E : ℝ)
    (rad : j=D-I+2*(P-B)) (ang : a= -2*(D-I)-2*(P-B))
    (rev : 0≤B) (soft : s≤D+P) (cost : 2*P+(29/20)*s≤E) :
    s-(2*j+a)/2 ≤ D+B ∧ 2*j+a+(29/20)*s ≤ E := by
  constructor <;> linarith

-- Composition of the two per-event bounds with arbitrary nonnegative weights.
def Ticket (p s e : ℝ) := 2*p+(29/20)*s ≤ e
theorem mix (p s e q t h u : ℝ) (x : Ticket p s e) (y : Ticket q t h)
    (w : 0≤u) : Ticket (p+u*q) (s+u*t) (e+u*h) := by
  unfold Ticket at *
  linear_combination x + u*y

-- Derivative of each real quadrature of the radial action.
theorem radial (x v ω A B dv : ℝ) (ode : dv= -ω^2*x+A+B) :
    2*v*dv+2*ω^2*x*v = 2*v*A+2*v*B := by
  rw [ode]; ring

theorem inverseWork (x v ω A B : ℝ) :
    ((-v)^2+ω^2*x^2=v^2+ω^2*x^2) ∧
    2*(-v)*(A+B)= -(2*v*(A+B)) := by constructor <;> ring

-- Jacobian of u F(u.u) for a velocity impulse tangent z.
theorem split (x y a b : ℝ) :
    (x*a+y*b)^2+(x*b-y*a)^2=(x^2+y^2)*(a^2+b^2) := by ring
theorem kick (x y v w a b U H : ℝ) :
    a*(U*v+H*(x*v+y*w)*x)+b*(U*w+H*(x*v+y*w)*y)=
    v*(U*a+H*(x*a+y*b)*x)+w*(U*b+H*(x*a+y*b)*y) := by ring
end Traffic
#print axioms Traffic.product
#print axioms Traffic.atMostOne
#print axioms Traffic.singleCost
#print axioms Traffic.doubleCost
#print axioms Traffic.extents
#print axioms Traffic.invariant
#print axioms Traffic.gross
#print axioms Traffic.mix
#print axioms Traffic.radial
#print axioms Traffic.inverseWork
#print axioms Traffic.split
#print axioms Traffic.kick
