import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Stability

-- Q = numerator of x - F.  Unknown z=u+i v.
theorem resolvent (z x : ℝ) :
    (2+x)*(z+1)*(z+4) - (2/3)*(z+4) - (16/3)*(z+1) =
    (2+x)*z^2+(4+5*x)*z+4*x := by ring

-- No root with a nonzero imaginary part, by completing the square.
theorem realRoot (x u v : ℝ) (hx : 0 ≤ x)
    (re : (2+x)*(u^2-v^2)+(4+5*x)*u+4*x = 0)
    (im : 2*(2+x)*u*v+(4+5*x)*v = 0) : v = 0 := by
  by_contra hn
  have eq : 2*(2+x)*u+(4+5*x) = 0 := by
    apply (mul_eq_zero.mp (show (2*(2+x)*u+(4+5*x))*v = 0 by linarith)).resolve_right hn
  have e : 4*(2+x)*((2+x)*(u^2-v^2)+(4+5*x)*u+4*x)
      = (2*(2+x)*u+(4+5*x))^2-4*(2+x)^2*v^2-(16+8*x+9*x^2) := by ring
  rw [eq,re] at e
  nlinarith [sq_nonneg ((2+x)*v)]

-- t+i w is the temporal exponent. k is the norm of the spatial momentum.
theorem noGrowing (x u v k t w : ℝ) (hx : 0 ≤ x) (ht : 0 < t)
    (hu : u = k^2+t^2-w^2) (hv : v = 2*t*w)
    (re : (2+x)*(u^2-v^2)+(4+5*x)*u+4*x = 0)
    (im : 2*(2+x)*u*v+(4+5*x)*v = 0) : False := by
  have eq := realRoot x u v hx re im
  have hw := (mul_eq_zero.mp (hv.symm.trans eq)).resolve_left
    (show 2*t ≠ 0 by positivity)
  rw [hw] at hu
  have up : 0 < u := by nlinarith [sq_pos_of_pos ht, sq_nonneg k]
  rw [eq, zero_pow (by decide : 2 ≠ 0), sub_zero] at re
  exact (ne_of_gt (show 0 < (2+x)*u^2+(4+5*x)*u+4*x by positivity)) re

theorem interlace (x : ℝ) (hx : 0 ≤ x) :
    (2+x)*1^2-(4+5*x)*1+4*x < 0 ∧
    (2+x)*2^2-(4+5*x)*2+4*x ≤ 0 ∧
    (2+x)*4^2-(4+5*x)*4+4*x > 0 := by
  constructor
  · linarith
  constructor <;> linarith

-- contact-subtracted propagator y. A positive massless residue forces z*y ≥ 1.
theorem uv (z y C : ℝ) (hz : 0 < z) (big : C < z)
    (decay : z^2*y ≤ C) (pole : 1 ≤ z*y) : False := by
  nlinarith [mul_le_mul_of_nonneg_left pole hz.le]

theorem residues (z : ℝ) :
    (z+1)*(z+4) = (1/2)*(2*z*(z+2)) + 2*(z+2) + z := by ring

end Stability
#print axioms Stability.resolvent
#print axioms Stability.realRoot
#print axioms Stability.noGrowing
#print axioms Stability.interlace
#print axioms Stability.uv
#print axioms Stability.residues

-- At finite density the equation separates in G instead of z.
theorem finiteReal (x u v : ℝ) (hx : 0 ≤ x)
    (re : 4*x*(u^2-v^2)+(4+5*x)*u+(2+x) = 0)
    (im : 8*x*u*v+(4+5*x)*v = 0) : v = 0 := by
  by_contra hn
  have eq : 8*x*u+(4+5*x) = 0 := by
    apply (mul_eq_zero.mp (show (8*x*u+(4+5*x))*v = 0 by linarith)).resolve_right hn
  have e : 16*x*(4*x*(u^2-v^2)+(4+5*x)*u+(2+x))
      = (8*x*u+(4+5*x))^2-64*x^2*v^2-(16+8*x+9*x^2) := by ring
  rw [eq,re] at e
  nlinarith [sq_nonneg (x*v)]

theorem finiteNegative (x u : ℝ) (hx : 0 ≤ x)
    (re : 4*x*u^2+(4+5*x)*u+(2+x) = 0) : u ≤ -(1/4) := by
  by_contra! h
  have ha : 0 < 1+u := by linarith
  have hb : 0 < 1+4*u := by linarith
  have hc : 0 ≤ x*(1+u)*(1+4*u) := by positivity
  linarith
#print axioms finiteReal
#print axioms finiteNegative
