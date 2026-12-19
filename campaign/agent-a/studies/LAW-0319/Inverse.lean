import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Inverse
-- Smoothed ratios squared, aside from factor 4
def F (a b : ℝ) := (a+b)^2*a*b

theorem strict (a b c d : ℝ) (ha : 0<a) (hb : 0<b)
    (ac : a<c) (bd : b≤d) : F a b < F c d := by
  have hc : 0<c := by linarith
  have hd : 0<d := by linarith
  have h : (a+b)^2 < (c+d)^2 := by nlinarith
  unfold F
  have mid : (a+b)^2*a < (c+d)^2*c := by gcongr
  exact lt_of_lt_of_le (mul_lt_mul_of_pos_right mid hb) (mul_le_mul_of_nonneg_left bd (by positivity))

theorem alternate (a b c d : ℝ) (ha : 0<a) (hb : 0<b)
    (same : F a b = F c d) (ac : a<c) : d<b := by
  by_contra! h
  exact (strict a b c d ha hb ac h).ne same

theorem parity (a b c d : ℝ) (ab : a=b) (cd : c=d)
    (h : a<c) (g : d<b) : False := by linarith

-- At an extremal edge, two secant ratios both exceed the reciprocal maximum.
theorem extreme (p q r : ℝ) (_hp : 1<p) (hq : 1<p*q) (hr : 1<p*r)
    (eq : p^2*q*r=1) : False := by
  have h : 1 < (p*q)*(p*r) := one_lt_mul_of_lt_of_le hq hr.le
  rw [show (p*q)*(p*r)=p^2*q*r by ring,eq] at h
  exact lt_irrefl _ h

theorem adjacent (x y u v r : ℝ) (_hy : 0<y) (_hx : 0<x)
    (hu : x<r*u) (hv : y≤r*v) : x+y<r*(u+v) := by
  nlinarith

theorem reciprocal (a b c d : ℝ) (ha : 0<a) (_hb : 0<b)
    (ab : a*b=1) (cd : c*d=1) (h : a=c) : b=d := by
  subst c; nlinarith

theorem blind (x y z : ℝ) (h : x+y=0) (g : y+z=0) : x=z := by linarith

theorem local_rival (a n g r : ℝ) (hr : r≠0) (ha : a≠0) :
    n*r*(g/r)^2*(r*a)=n*g^2*a ∧ (n*r)/(r*a)=n/a := by
  constructor <;> field_simp <;> ring
end Inverse
#print axioms Inverse.strict
#print axioms Inverse.alternate
#print axioms Inverse.parity
#print axioms Inverse.extreme
#print axioms Inverse.adjacent
#print axioms Inverse.reciprocal
#print axioms Inverse.blind
#print axioms Inverse.local_rival
