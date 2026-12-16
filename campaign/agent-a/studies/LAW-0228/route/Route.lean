import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
namespace Routes
theorem flight (x y k l p q u : ℝ) (h : 2*p*q=k^2+l^2) :
    (p*x+u*k)^2+(p*y+u*l)^2 =
      p*(p*(x^2+y^2)+2*u*(x*k+y*l)+2*u^2*q) := by
  linear_combination -u^2*h
theorem concatenate (I D Q u v : ℝ) :
    (I+2*u*D+2*u^2*Q)+2*v*(D+2*u*Q)+2*v^2*Q =
    I+2*(u+v)*D+2*(u+v)^2*Q := by ring
theorem staging (x y t b : ℝ) (h : x ≤ 1+b) (g : 2-b ≤ y) (p : 2*b ≤ 1) :
    (1-2*b)^2 ≤ 2*((x-t)^2+(y-t)^2) := by
  nlinarith [sq_nonneg (x+y-2*t), mul_nonneg (show 0≤y-x-(1-2*b) by linarith)
    (show 0≤y-x+(1-2*b) by linarith)]
theorem pressure (u a b : ℝ) (p : 0≤u) (q : u≤1)
    (s : 0≤a) (t : a≤b) : 0 ≤ (1-u)*a ∧ (1-u)*a≤b := by
  constructor
  · exact mul_nonneg (by linarith) s
  · nlinarith
#print axioms flight
#print axioms concatenate
#print axioms staging
#print axioms pressure
end Routes
