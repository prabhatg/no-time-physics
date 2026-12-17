import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Wall

theorem kink (p f : ℝ) :
    16*p^2+f^2 = (4*p-f)^2+8*p*f := by ring

theorem kinkBound (p f : ℝ) : 8*p*f ≤ 16*p^2+f^2 := by
  rw [kink]
  linarith [sq_nonneg (4*p-f)]

theorem staticTrace (p f : ℝ) (h : 4*p=f) :
    4*f^2+32*p^2=3*(16*p^2+f^2) := by rw [← h]; ring

theorem pressure (rho w u : ℝ) (hp : 0 < rho)
    (h : rho-3*w*rho=3*(1-u)*rho) : w=u-2/3 := by
  apply (mul_right_cancel₀ hp.ne' : w*rho=(u-2/3)*rho → w=u-2/3)
  linarith

theorem parity (p q : ℝ) : (p-q)^2-(p+q)^2= -4*p*q := by ring

noncomputable def bias (x : ℝ) := (1-8*x^7+7*x^8)/16

theorem vacua : bias 1=0 ∧ bias (-1)=1 := by
  constructor <;> unfold bias <;> ring

theorem derivative (x : ℝ) :
    (-8*7*x^6+7*8*x^7)/16=7/2*x^6*(x-1) := by ring

theorem boundBias (f d h : ℝ) (hd : 0≤d) (hh : 99/100 ≤ h) :
    99*d/100 ≤ f^2+d*h := by
  nlinarith [mul_nonneg hd (sub_nonneg.mpr hh), sq_nonneg f]

theorem timeGate (s d h H c : ℝ) (hs : 0<s) (hh : h≤H)
    (hc : 0≤c) (hd : c*s*H≤d) : c*s*h≤d := by
  exact le_trans (mul_le_mul_of_nonneg_left hh (mul_nonneg hc hs.le)) hd

theorem density (s A h M : ℝ) (hp : 0<h) (hdom : A*s=3*M^2*h) :
    A*s*h=3*M^2*h^2 ∧ 0<h^2 := by
  rw [hdom]
  constructor
  · ring
  · positivity

theorem discrete (x a b : ℝ) :
    16*x^2+(a^2+b^2)/2-4*x*(a+b)=(4*x-(a+b)/2)^2+(a-b)^2/4 := by ring

theorem chord (x y z t : ℝ) (hz : z=(1-t)*x+t*y) :
    (1-t)*x^4+t*y^4-z^4 =
    t*(1-t)*(x-y)^2*(t*(x^2+2*x*z+3*z^2)+(1-t)*(y^2+2*y*z+3*z^2)) := by
  rw [hz]
  ring

theorem chordFactor (x z A : ℝ) (hx : x^2≤A^2) (hz : z^2≤A^2) :
    x^2+2*x*z+3*z^2 ≤ 6*A^2 := by nlinarith [sq_nonneg (x-z)]

theorem chordBound (x y z A t : ℝ) (hx : x^2≤A^2) (hy : y^2≤A^2)
    (hz : z^2≤A^2) (ha : z=(1-t)*x+t*y) (ht : 0≤t) (ht' : t≤1) :
    (1-t)*x^4+t*y^4-z^4 ≤ t*(1-t)*(x-y)^2*(6*A^2) := by
  rw [chord x y z t ha]
  have h : 0≤1-t := by linarith
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  linarith [mul_le_mul_of_nonneg_left (chordFactor x z A hx hz) ht,
            mul_le_mul_of_nonneg_left (chordFactor y z A hy hz) h]

theorem edgeBudget (d h D A E C u v : ℝ)
    (hd : 0≤d) (hh : 0≤h) (hs : d≤D)
    (he : h*E=16*d^2+h^2*(u^2+v^2)/2)
    (hc : C≤d*((u+v)/2+A^2*d^2)) :
    8*h*C≤h*E*(1+h*A^2*D/2) := by
  have hb : 4*d*(h*u+h*v)≤h*E := by
    rw [he]
    nlinarith [discrete d (h*u) (h*v), sq_nonneg (4*d-(h*u+h*v)/2), sq_nonneg (h*u-h*v)]
  have hk : 16*d^2≤h*E := by
    rw [he]
    have hq : 0≤h^2*(u^2+v^2)/2 := by positivity
    linarith
  have hk' := mul_le_mul hs hk (by positivity) (le_trans hd hs)
  have hq := mul_le_mul_of_nonneg_left hk' (show 0≤h*A^2/2 by positivity)
  linarith [mul_le_mul_of_nonneg_left hc (show 0≤8*h by positivity)]
#print axioms kink
#print axioms kinkBound
#print axioms staticTrace
#print axioms pressure
#print axioms parity
#print axioms vacua
#print axioms derivative
#print axioms boundBias
#print axioms timeGate
#print axioms density
#print axioms discrete
#print axioms chord
#print axioms chordFactor
#print axioms chordBound
#print axioms edgeBudget
end Wall
