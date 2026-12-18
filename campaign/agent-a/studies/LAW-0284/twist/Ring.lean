import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Mixed

theorem lattice (p q w t n : ℤ) (he : w+t=2*n) :
    p*w+q*t=(2*p)*n + (q-p)*t := by
  rw [show w=2*n-t by omega]
  ring

theorem allowed (p q n m : ℤ) :
    p*(2*n-m)+q*m=(2*p)*n+(q-p)*m := by ring

theorem oddCharges (p q w t n : ℤ) (he : w+t=2*n) :
    (2*p+1)*w+(2*q+1)*t=2*(p*w+q*t+n) := by
  nlinarith only [he]

theorem su2 (x h c : ℝ) :
    (1-x^2)^2 + 4*x^2*c^2 - 2*x*(1+x^2)*c*h + x^2*h^2 =
    1+x^2+x^4+2*x^2*(2*c^2-1) - 2*x*(1+x^2)*c*h + x^2*(h^2-1) := by ring

theorem twice (u v w c : ℝ) :
    (u+v*c+w*(2*c^2-1))^2 =
      (u^2+(v^2+w^2)/2) + v*(2*u+w)*c + (2*u*w+v^2/2)*(2*c^2-1)
      + v*w*(4*c^3-3*c) + w^2/2*(8*c^4-8*c^2+1) := by ring

theorem harmonic (u v w : ℝ) (hu : 0 < u) (hv : 0 < v) (hw : 0 ≤ w) :
    0 < v*(2*u+w) := mul_pos hv (by linarith)

theorem mixedSign (a b : ℝ) : (-a)*(-b)=a*b ∧ (-a)*b=-(a*b) ∧ a*(-b)=-(a*b) := by
  constructor
  · ring
  constructor <;> ring

#print axioms lattice
#print axioms allowed
#print axioms oddCharges
#print axioms su2
#print axioms twice
#print axioms harmonic
#print axioms mixedSign
end Mixed
