import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Flux
theorem displacement (d x a b : ℝ) (e : d=x+a*b) :
    x=d-a*b := by linarith

theorem total (s e b f p h : ℝ) :
    32*p*(f+s*e*b-3*h*p)-32*f*p -32*s*p*e*b+96*h*p^2=0 := by ring

theorem curlWork (e b a d j k : ℝ) :
    e*(a*j-k+d)+b*j-a*e*j = b*j-e*k+e*d := by ring

theorem pump (r w x p h : ℝ) (force : r= -32*x*p-32*h)
    (work : w= -32*x*p) : r+32*h=w := by linarith

theorem aggregate (u v s t x y : ℝ)
    (a : u=s+x) (b : v=t+x+y) : v-u=t-s+y := by linarith

theorem third (x y z : ℝ) :
    (x+y+z)^4-(x+y)^4-(x+z)^4-(y+z)^4+x^4+y^4+z^4 =
       12*x*y*z*(x+y+z) := by ring

theorem variation (v a b c d e f j : ℝ)
    (p : 0 ≤ v) (p1 : 0 ≤ a) (p2 : 0 ≤ b) (p3 : 0 ≤ c)
    (p4 : 0 ≤ d) (p5 : 0 ≤ e) (p6 : 0 ≤ f) (p7 : 0 ≤ j) :
    24*v*a*b*c ≤ 24*v*a*b*c + 12*v^2*(d*c+e*b+f*a) + 4*v^3*j := by
  have h : 0 ≤ 12*v^2*(d*c+e*b+f*a)+4*v^3*j := by positivity
  linarith

theorem tripleGap (s a b c : ℝ) (p : 0 ≤ s)
    (x : s ≤ a) (y : s ≤ b) (z : s ≤ c) :
    36*s^4 ≤ 12*a*b*c*(a+b+c) := by
  have h1 : 0 ≤ a := by linarith
  have h2 : 0 ≤ b := by linarith
  have h3 : 0 ≤ c := by linarith
  have ab := mul_le_mul x y p (by linarith : 0 ≤ a)
  have abc := mul_le_mul ab z p (by positivity : 0 ≤ a*b)
  have h := mul_le_mul abc (by linarith : 3*s ≤ a+b+c) (by positivity)
    (by positivity : 0 ≤ a*b*c)
  linarith

theorem quarticDelta (x y : ℝ) :
    x^4-y^4=(x-y)*(x+y)*(x^2+y^2) := by ring

theorem char (bt bz et ez u : ℝ) (induction : bt=ez)
    (field : et=bz+u) : (et+bt)-(ez+bz)=u ∧ (et-bt)+(ez-bz)=u := by
  constructor <;> linarith

theorem feedback (q b c : ℝ) (a : q ≤ b+c*q) :
    (1-c)*q ≤ b := by linarith

theorem contrast (u v m n e h : ℝ)
    (a : m-n ≥ h) (b : v ≤ -m/4+e) (c : u ≥ -n/4-e) :
    v-u ≤ -h/4+2*e := by linarith

theorem polarity (x e a b : ℝ) (eq : x=e-a*b) :
    -x= -e-a*(-b) := by rw [eq]; ring

theorem fluxZero (x b e a : ℝ) (flow : x=e+a*b) (zero : x=0) :
    e= -a*b := by linarith
theorem direct8 (s : ℝ) :
    (s+s+s)^8-3*(s+s)^8+3*s^8=5796*s^8 := by ring
theorem trace (y p lap force grad : ℝ) :
  4*(1-y^4)^2+32*grad-32*p^2 =
  4-4*y^8-16*(2*p^2+2*y*(lap+y^3*(1-y^4)/4+y^3*force)-2*y*lap-2*grad)+
  32*y^4*force := by ring
theorem weighted (x n q p b : ℝ) (a : x= -4*n-16*q+b) (h : 3*p= -x) :
    3*p=4*n+16*q-b := by linarith
theorem weightedLower (x n q p b lo err errQ errB : ℝ) (a : x= -4*n-16*q+b)
    (h : 3*p= -x) (j : n≥lo-err) (k : q≥ -errQ) (r : b≤errB) :
    3*p≥4*lo-4*err-16*errQ-errB := by linarith
#print axioms displacement
#print axioms total
#print axioms curlWork
#print axioms pump
#print axioms aggregate
#print axioms third
#print axioms variation
#print axioms tripleGap
#print axioms quarticDelta
#print axioms char
#print axioms feedback
#print axioms contrast
#print axioms polarity
#print axioms fluxZero
#print axioms direct8
#print axioms trace
#print axioms weighted
#print axioms weightedLower
end Flux
