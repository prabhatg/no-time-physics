import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace First
theorem node (q p g l : ℝ) :
  32*p*(l+q^3*(1-q^4)/4-g*p)-8*(1-q^4)*q^3*p=32*p*l-32*g*p^2 := by ring
theorem edge (a b u v : ℝ) :
  u*(b-a)+v*(a-b)+(b-a)*(v-u)=0 := by ring
theorem work (k d u : ℝ) :
  4-(4*u+2*d-2*k)=6*k+2*d+4*(1-u-d-k) := by ring
theorem virial (k d y4 y8 : ℝ) :
  4*(1-2*y4+y8)+2*d-2*k = 4*(1-y8)-2*(k-d+4*y4-4*y8) := by ring
theorem impulse (p a q v m k : ℝ) :
  a*v+p*(-(m+k^2)*q)-(-m*p)*q-a*v= -k^2*p*q := by ring
theorem pulse (r k : ℝ) :
  (r*k)^2+(-r*k)^2=2*r^2*k^2 := by ring
theorem matching (a b : ℝ) (h : a^2=8) :
  32*(-a*(3*a*b)-2*a*(a*b))= -1280*b := by linear_combination -160*b*h
theorem filter (u f d d2 : ℝ) (h : u*d2+6*d+u*f=0) :
   6*f+6*u*d+u^2*d2+(u^2-6)*f=0 := by linear_combination u*h
theorem momentA (u f d d2 : ℝ) (h : u*d2+6*d+u*f=0) :
   2*u*(f^2+d^2)+2*u^2*(f*d+d*d2)=2*u*(f^2-5*d^2) := by linear_combination 2*u*d*h
theorem momentB (u f d d2 : ℝ) (h : u*d2+6*d+u*f=0) :
   f*d+u*(d^2+f*d2)+5*f*d=u*(d^2-f^2) := by linear_combination f*h
theorem moments (m n : ℝ) (a : m-5*n=0) (b : n-m= -5/2) :
   m=25/8 ∧ n=5/8 := by constructor <;> linarith
theorem shell (s b t : ℝ) :
  (15/8:ℝ)*(8*s-8*b)*t=15*t*(s-b) := by ring
theorem retarded (s b t i : ℝ) :
   -(32*i)*t^2*15*(s-b)/1280 = -3*i*t^2*(s-b)/8 := by ring
theorem delay (x y z : ℝ) : (x+z)-(y+z)=x-y := by ring
theorem rmsScaling (r u k : ℝ) :
   (r*u^4)^2*k^2 = r^2*u^6*(u*k)^2 := by ring
theorem meanShift (x y : ℝ) :
  ((x+y)^3+(x-y)^3)/2=x^3+3*x*y^2 := by ring
theorem recordScale (a b t x y : ℝ) (h : a*b=1) :
  (a*t)^2*(b^2*x-b^2*y)=t^2*(x-y) := by
  linear_combination t^2*(x-y)*(a*b+1)*h
theorem heatCost (k d u : ℝ) (h : k+d+u≤1) (p : 0≤d) (q : 0≤u) :
   k≤1 := by linarith
theorem cutoff (u f d : ℝ) (a : 0≤u) :
   0≤u*(f^2+d^2) := by positivity
theorem feedback (a b x y r u : ℝ) (hx : r ≤ x) (hy : r ≤ y) (hr : 0 ≤ r)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : 2.50 ≤ a+b) (hu : -0.1*r ≤ u) :
    2.4*r ≤ a*x+b*y+u := by
  nlinarith [mul_le_mul_of_nonneg_left hx ha, mul_le_mul_of_nonneg_left hy hb,
    mul_le_mul_of_nonneg_right hs hr]

theorem iterate (r : ℕ → ℝ) (bound : ∀ i, 2.4*r i ≤ r (i+1)) (n : ℕ) :
    2.4^n*r 0 ≤ r n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    nlinarith [bound n]
#print axioms node
#print axioms edge
#print axioms work
#print axioms virial
#print axioms impulse
#print axioms pulse
#print axioms matching
#print axioms filter
#print axioms momentA
#print axioms momentB
#print axioms moments
#print axioms shell
#print axioms retarded
#print axioms delay
#print axioms rmsScaling
#print axioms meanShift
#print axioms recordScale
#print axioms heatCost
#print axioms cutoff
#print axioms feedback
#print axioms iterate
end First
