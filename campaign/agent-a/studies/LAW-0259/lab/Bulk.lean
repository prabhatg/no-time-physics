import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Bulk

theorem matchVacuum (s k : ℝ) : s*k*0^2 = 0 ∧ s*k*0 = 0 := by
  constructor <;> ring

theorem charge (g h i l e H I L E : ℝ)
    (a : g=1) (b : h=0) (c : i=0) (d : l=0) (f : e=0) :
    g+h*H+i*I+l*L+e*E=1 := by rw [a,b,c,d,f]; ring

theorem stationary (t d y : ℝ) (h : 2*t+d+y=0) : 2*(t+d)=d-y := by linarith

theorem reduce (t d y : ℝ) :
    2*((t+d)^2+t^2)+4*y*t = (2*t+d+y)^2+(d-y)^2-2*y^2 := by ring

theorem minimum (t d y : ℝ) (h : 2*t+d+y=0) (j : d=y) :
    t+d=0 ∧ t= -y := by constructor <;> linarith

theorem reverse (k y p : ℝ) (h : 0<k) (j : 0<y) :
    (-k*p^2/2-y)^2 ≥ y^2 := by
  have h1 : 0 ≤ k*p^2*y := by positivity
  nlinarith [sq_nonneg (k*p^2/2)]

theorem portal (k y p c s : ℝ) :
    (s*k*p^2/2-y)^2 + 2*y*c*k*p^2 =
    y^2+2*y*k*(c-s/2)*p^2+(s*k*p^2/2)^2 := by ring

theorem threshold (a b q : ℝ) (h : a< b/2) (j : 0<q) :
    q*(a-b/2)<0 := mul_neg_of_pos_of_neg j (by linarith)

theorem mode (x s d : ℝ) (h : x^2 < s/2) (j : 1/2 < d) :
    x^2-s*d < 0 := by nlinarith

theorem charpoly (x r z : ℝ) (h : z^2=r) :
    (1-x)*(2*r-x)-z^2=x^2-(1+2*r)*x+r := by rw [h]; ring

theorem mix (x h t p : ℝ) (a : (1-x)*t + h*p=0) :
    ((1-x)^2+h^2)*t^2=h^2*(t^2+p^2) := by
  have b : (1-x)*t = -(h*p) := by linarith
  calc
    _ = ((1-x)*t)^2+h^2*t^2 := by ring
    _ = _ := by rw [b]; ring

theorem response (q t u g : ℝ) (h : g*t+(q+g)*u=0) :
    (q+g)*(t+u)=q*t := by linarith

theorem transfer (q t u g a : ℝ) (h : g*t+(q+g)*u=0) :
    (q+g)*(t+a*u)=(q+(1-a)*g)*t := by
  calc
    _ = (q+(1-a)*g)*t + a*(g*t+(q+g)*u) := by ring
    _ = _ := by rw [h]; ring

theorem fifth (q t u : ℝ) (j : 0<q) (h : (4*q)*t+(q+4*q)*u=0) :
    5*(t+u)=t := by
  apply mul_left_cancel₀ j.ne'
  linarith

theorem cavity (t d : ℝ) (h : 2*t+d=0) : 2*(t+d)=d := by linarith

theorem swap (t d y c : ℝ) :
    (t+d)^2+t^2+2*y*(t+c*d) = ((t+d)-d)^2+(t+d)^2+2*y*((t+d)+(c-1)*d) := by ring

theorem gradients (x y : ℝ) : (x+y)^2-x^2 = 2*x*y+y^2 := by ring

theorem residue (w b : ℝ) :
    (1+b)-2*b+(2+w)*b = (1+b)+w*b := by ring

theorem opposite (t d : ℝ) (h : 2*t+d=0) : (t+d)-d= -(t+d) := by linarith

#print axioms matchVacuum
#print axioms charge
#print axioms stationary
#print axioms reduce
#print axioms minimum
#print axioms reverse
#print axioms portal
#print axioms threshold
#print axioms mode
#print axioms charpoly
#print axioms mix
#print axioms response
#print axioms transfer
#print axioms fifth
#print axioms cavity
#print axioms swap
#print axioms gradients
#print axioms residue
#print axioms opposite
end Bulk
