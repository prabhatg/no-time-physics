import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Spin

theorem reflection (g : ℝ) (h : g = -g) : g = 0 := by linarith

theorem subtraction (v s j l : ℝ) (h : j = l) : v + 4*s*(j-l) = v := by
  rw [h]
  ring

theorem unmatched (j s k t : ℝ) (h : 2*k*t+4*s*j=0) :
    k*t = -2*s*j := by linarith

theorem misalignment (t x y : ℝ) (h : t+x+(t+y)=0) :
    2*(t+x)=x-y := by linarith

theorem oddSlope (p q r x y : ℝ) (h : x^2 + y^2 = 1) :
    (p*x+q*y)^2+(q*x-p*y)^2 + r = p^2+q^2 + r := by
  calc
    _ = (p^2+q^2)*(x^2+y^2) + r := by ring
    _ = _ := by rw [h]; ring

theorem transfer (g w b M f c n s : ℝ)
    (h : g*M = -b*c^2*s) (j : w*f = -n*c*s) :
    c*w*f*b = n*M*g := by
  calc
    _ = c*b*(w*f) := by ring
    _ = n*(g*M) := by rw [h,j]; ring
    _ = _ := by ring

theorem constant (g w b M f c n L h k : ℝ)
    (a : c*w*f*b=n*M*g) (d : L*k=h*f) :
    c*w*L*k*b = h*n*M*g := by
  calc
    _ = c*w*(L*k)*b := by ring
    _ = h*(c*w*f*b) := by rw [d]; ring
    _ = _ := by rw [a]; ring

theorem isoscalar (p n t : ℝ) : p+t-(n+t)=p-n := by ring

theorem isovector (p n x y : ℝ) :
    p + 0.88*x - 0.39*y - (n + 0.88*y - 0.39*x) = (p-n) + 1.27*(x-y) := by ring

theorem nonzero (p n : ℝ) (h : p ≤ -0.44) (k : -0.05 ≤ n) :
    p-n ≤ -0.39 := by linarith

theorem blind (p n u v x : ℝ) (h : p+u*x = n+v*x) : p-n=(v-u)*x := by
  linarith

theorem load (n t s m k : ℝ) :
   k*t^2/2 + n*(m-s*t^2/2) = n*m + (k-n*s)*t^2/2 := by ring

theorem clock (x t a : ℝ) : (x+t*a)^2-x^2=2*x*t*a+t^2*a^2 := by ring

theorem spinCount (a s x y : ℝ) : (a*x)*(s*y)=(a*y)*(s*x) := by ring

theorem harmonic (x y : ℝ) : (x+y)^7+
    (x-y)^7-2*x^7=2*(21*x^5*y^2+35*x^3*y^4+7*x*y^6) := by ring

theorem covariance (x u v : ℝ) :
    x^7 -21*x^5*v+105*x^3*v^2-105*x*v^3
    +21*(x^5-10*x^3*v+15*x*v^2)*u+105*(x^3-3*x*v)*u^2+105*x*u^3 =
    x^7+21*x^5*(u-v)+105*x^3*(u-v)^2+105*x*(u-v)^3 := by ring

theorem shift (d x : ℝ) (h : 32*x+144*d=0) :
    2*(7*x+21*d) = -21*d := by linarith

theorem impulse (xi phi g w dt k : ℝ) (h : phi=k*xi) (r : w=k*g) :
  phi+dt*w=k*(xi+dt*g) := by rw [h,r];ring

theorem moving (p k dg drift dt : ℝ)
  (h : p = k*dg + drift) : p*dt - k*(dg*dt) = drift*dt := by rw [h]; ring
#print axioms reflection
#print axioms subtraction
#print axioms unmatched
#print axioms misalignment
#print axioms oddSlope
#print axioms transfer
#print axioms constant
#print axioms isoscalar
#print axioms isovector
#print axioms nonzero
#print axioms blind
#print axioms load
#print axioms clock
#print axioms spinCount
#print axioms harmonic
#print axioms covariance
#print axioms shift
#print axioms impulse
#print axioms moving
end Spin
