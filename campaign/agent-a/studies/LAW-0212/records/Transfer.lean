import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Transfer
theorem exchange (a b g h t r : ℝ) (hp : g*h=1) :
    (a*g*t)*(b*h*t)*r^2=(a*r)*(b*r)*t^2 := by
  calc
    _ = (g*h)*((a*r)*(b*r)*t^2) := by ring
    _ = _ := by rw [hp,one_mul]

theorem unique (x y c d : ℝ) (px : 0<x) (py : 0<y) (pc : 0<c)
    (a : c*x^2=d) (b : c*y^2=d) : x=y := by
  have u : x^2=y^2 := mul_left_cancel₀ pc.ne' (a.trans b.symm)
  nlinarith

theorem overlap (x t : ℝ) (p : 0<t) (lo : 9*t ≤ 10*x)
    (hi : 50*x ≤ 44*t) : False := by linarith

theorem hidden (a g t d u : ℝ) (h : d*u=t) :
    a*(g*d)*u=a*g*t := by rw [← h]; ring

theorem globalScale (a b r t u v : ℝ) (h : u*v=1) :
    (a*u)*(r*v)=a*r ∧ (b*u)*(t*v)=b*t := by
  constructor
  · calc
      _ = (a*r)*(u*v) := by ring
      _ = _ := by rw [h,mul_one]
  · calc
      _ = (b*t)*(u*v) := by ring
      _ = _ := by rw [h,mul_one]

theorem pair {K : Type} [Field K] (i j a b x y : K) (h : i≠j) (f : a+i*b=x+i*y)
    (g : a+j*b=x+j*y) : a=x ∧ b=y := by
  have s : (i-j)*(b-y)=0 := by
    calc
      _ = ((a+i*b)-(x+i*y))-((a+j*b)-(x+j*y)) := by ring
      _ = _ := by rw [f,g,sub_self,sub_self,sub_self]
  have e := sub_eq_zero.mp ((mul_eq_zero.mp s).resolve_left (sub_ne_zero.mpr h))
  rw [e] at f
  exact ⟨add_right_cancel f,e⟩

theorem triple {K : Type} [Field K] (a b : K) : a+(a+2*b)=2*(a+b) := by ring

#print axioms exchange
#print axioms unique
#print axioms overlap
#print axioms hidden
#print axioms globalScale
#print axioms pair
#print axioms triple
end Transfer
