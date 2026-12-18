import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
namespace Odd
theorem allocation (a b : ℕ) (ha : a ≥ 1) (hb : b ≥ 1)
    (tot : a+b ≤ 2) : a=1 ∧ b=1 := by omega

theorem chirality (x r m : ℚ) :
    2*(-2*x+r)*(x^2-2*x*r+m) =
      -4*x^3+10*x^2*r-4*x*(r^2+m)+2*r*m := by ring

theorem minus (h : ℤ) (hi : h ≤ 2) (c : ℤ) (lo : -1 ≤ c) :
    -144+40*h-4*(3+2*c)<0 := by omega

theorem average (r t : ℚ) :
    ((r^2+t^2+3*r*t)+(r^2+t^2-r*t))/2 =
    r^2+t^2+r*t := by ring
#print axioms allocation
#print axioms chirality
#print axioms minus
#print axioms average
end Odd
