import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Chiral

theorem integrate (a b p q u d : ℝ) (h : p^2+q^2=1) (k : a^2+b^2=1) :
    ((u+d*p)*a+d*q*b)^2+((u+d*p)*b-d*q*a)^2 =
      u^2+d^2+2*u*d*p := by
  calc
    _ = ((u+d*p)^2+d^2*q^2)*(a^2+b^2) := by ring
    _ = u^2+2*u*d*p+d^2*(p^2+q^2) := by rw [k];ring
    _ = _ := by rw [h];ring

theorem interior (u d h c r x : ℝ)
    (a : x^2-r^2=2*u*d*c) (b : h*r=u*d) :
    2*r*(-x+r+h*c)=(x-r)^2 := by
  calc
    _ = -2*r*x+2*r^2+2*(h*r)*c := by ring
    _ = _ := by rw [b]; linarith

theorem thresholds (u d h : ℝ)
    (a : h*(u+d)>u*d) (b : h*(d-u)<u*d) :
    0<h*(u+d)-u*d ∧ 0<u*d-h*(d-u) := by
  constructor <;> linarith

theorem gap (u d : ℝ) :
    (u+d)^2 - (d-u)^2 = 4*u*d := by ring

theorem projection (u d h x y z t : ℝ)
    (a : u*x=t) (b : d*y=t) (c : h*z=t) :
    u*x^2+d*y^2+h*z^2=t*(x+y+z) := by
  calc
    _ = (u*x)*x+(d*y)*y+(h*z)*z := by ring
    _ = _ := by rw [a,b,c]; ring

theorem angularStability (u d h x y z t i j k : ℝ)
    (a : u*x=t) (b : d*y=t) (c : h*z=t) (s : i+j+k=0) :
    u*(x+i)^2+d*(y+j)^2+h*(z+k)^2-(u*x^2+d*y^2+h*z^2)
      = u*i^2+d*j^2+h*k^2 := by
  calc
    _ = u*i^2+d*j^2+h*k^2+2*((u*x)*i+(d*y)*j+(h*z)*k) := by ring
    _ = _ := by rw [a,b,c]; linarith [congrArg (fun w : ℝ => t*w) s]

theorem shape (p q r : ℝ) :
    (p+q+r)^3-(p^3+q^3+r^3)=3*(p+q)*(q+r)*(r+p) := by ring

theorem susceptibility (u d h x y z t : ℝ)
    (a : x+y+z=1) (b : u*x=t) (c : d*y=t) (e : h*z=t) :
    (u*d+d*h+h*u)*t=u*d*h := by
  calc
    _ = u*d*h*(x+y+z) := by
      calc
        _ = u*d*(h*z)+d*h*(u*x)+h*u*(d*y) := by rw [b,c,e];ring
        _ = _ := by ring
    _ = _ := by rw [a];ring

theorem transverse (u m x y : ℝ) (h : u*x=m) :
    (u*y^2-2*m*y)+m*x=u*(y-x)^2 := by rw [← h];ring

theorem radial (m r l : ℝ) (h : r^2=m^2+l^2) :
    (m^2-m*r)*(r+m) = -m*l^2 := by
  calc
    _ = m*(m^2-r^2) := by ring
    _ = _ := by rw [h];ring

theorem phase (a b t d : ℝ) (h : a*t+b*(t+d)=0) :
    (a+b)*t= -b*d := by linarith

theorem residual (a b t d : ℝ) (h : a*t+b*(t+d)=0) (k : b=a) :
    a*(2*t+d)=0 := by rw [k] at h;linarith

#print axioms integrate
#print axioms interior
#print axioms thresholds
#print axioms gap
#print axioms projection
#print axioms angularStability
#print axioms shape
#print axioms susceptibility
#print axioms transverse
#print axioms radial
#print axioms phase
#print axioms residual
end Chiral

namespace Gap

theorem dispersion (k l m p : ℝ) (h : k^2+l^2=1) :
    m^2+p^2-(k*m+l*p)^2=(k*p-l*m)^2 := by
  calc
    _ = (k^2+l^2)*(m^2+p^2)-(k*m+l*p)^2 := by rw [h];ring
    _ = _ := by ring

theorem effective (e b k l p m : ℝ) (h : k*b+l*p ≤ e) :
    m-(1-k)*b+l*p ≤ e-(b-m) := by linarith

theorem entropy (s z t e b g n : ℝ)
    (a : s*t ≤ e-(b-g)*n+t*z) (h : 0 < t) (c : e=b*n) :
    s ≤ (g*n)/t + z := by
  rw [c] at a
  rw [add_comm,← sub_le_iff_le_add',le_div_iff₀ h]
  linarith

theorem inverse (b g s z n t e : ℝ)
    (a : s*t ≤ e-(b-g)*n+t*z) (h : e=b*n) :
    t*(s-z) ≤ g*n := by rw [h] at a;linarith

theorem coldRatio (p c n : ℝ) :
    (c*p)*n=p*(c*n) := by ring

theorem commonMass (c m : ℝ) (h : c^3*m=1) :
    (c*m)*c^2=1 := by rw [← h];ring

theorem freeEnergy (z e b n t s : ℝ) (h : 0 ≤ e-b*n+t*z-t*s) :
    s*t ≤ e-b*n+t*z := by linarith

#print axioms dispersion
#print axioms effective
#print axioms entropy
#print axioms inverse
#print axioms coldRatio
#print axioms commonMass
#print axioms freeEnergy
end Gap
