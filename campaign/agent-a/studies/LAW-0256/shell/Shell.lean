import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
namespace Shell

theorem norm (a r s : ℝ) (pos : s ≠ 0) (h : s^2=a^2-r^2) :
    (a/s)^2-(-r/s)^2=1 := by
  field_simp
  linear_combination -h

theorem box (a r s : ℝ) (pos : s ≠ 0) (h : s^2=a^2-r^2) :
    (1/s-a^2/s^3)-(-1/s-r^2/s^3)-2*(-1/s)=3/s := by
  field_simp
  linear_combination s^3*h

theorem equalEnergy (u b v w : ℝ) (h : w*u*b=v) :
    16*w*((u+b)^2-(u-b)^2)=64*v := by linear_combination 64*h

theorem jacobi (v a h dt D V : ℝ) (s : v*dt+D=0) (f : a= -h*v) :
    -32*v*(V+a*dt)= -32*v*(V+h*D) := by
  rw [f]
  linear_combination 32*v*h*s

theorem expansion (p q r t : ℝ) :
    (p+q*t+r*t^2/2)^2=p^2+2*p*q*t+(q^2+p*r)*t^2+q*r*t^3+r^2*t^4/4 := by ring

theorem endpoint (a b p q c : ℝ) :
    32*c*p*(b-a)+16*c*(b-a)*(q-p)=16*c*(p+q)*(b-a) := by ring

theorem shellBound (W C M d T : ℝ)
    (h : W ≤ M*d + C*d*T*W) (a : C*d*T ≤ 1/2) (b : 0 ≤ W) :
    W ≤ 2*M*d := by
  have s := mul_le_mul_of_nonneg_right a b
  linarith

theorem lower (P E H D B : ℝ)
    (h : E+H*D≤B) (b : B < P) : -P+E+H*D<0 := by linarith

theorem incompatible (x a b : ℝ)
    (h : 101*a<99*b) (u : 100*x≤101*a) (v : 99*b≤100*x) : False := by linarith
#print axioms norm
#print axioms box
#print axioms equalEnergy
#print axioms jacobi
#print axioms expansion
#print axioms endpoint
#print axioms shellBound
#print axioms lower
#print axioms incompatible
end Shell
