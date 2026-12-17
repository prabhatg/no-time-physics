import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Dark

theorem traceLaw (s r w : ℝ) (h : 3*r*w = 4*s-r*3) :
    r*(1-3*w)=4*(r-s) := by linarith

theorem thermodynamic (k t dt : ℝ)
    (h : (1-t)*k-dt=4-t) : (1-t)*k = 4-t+dt := by linarith

theorem projection (a b c d y : ℝ) :
    (c^2+d^2)*((a+y*c)^2+(b+y*d)^2) =
    (a*d-b*c)^2+(a*c+b*d+y*(c^2+d^2))^2 := by ring

theorem unreachable (a b c d y limit : ℝ) (hd : 0 < c^2+d^2)
    (h : limit*(c^2+d^2) < (a*d-b*c)^2) :
    limit < (a+y*c)^2+(b+y*d)^2 := by
  by_contra! hc
  have hb := mul_le_mul_of_nonneg_left hc hd.le
  nlinarith [projection a b c d y, sq_nonneg (a*c+b*d+y*(c^2+d^2))]

theorem twoKnobs (a b c d e f u v : ℝ)
    (hu : (c*f-d*e)*u = e*b-f*a) (hv : (c*f-d*e)*v = d*a-c*b)
    (hn : c*f-d*e ≠ 0) : a+c*u+e*v=0 ∧ b+d*u+f*v=0 := by
  have dist (x : ℝ) (h : (c*f-d*e)*x=0) : x=0 := (mul_eq_zero.mp h).resolve_left hn
  constructor
  · apply dist
    nlinarith [congrArg (fun i : ℝ => i*c) hu, congrArg (fun i : ℝ => i*e) hv]
  · apply dist
    nlinarith [congrArg (fun i : ℝ => i*d) hu, congrArg (fun i : ℝ => i*f) hv]

#print axioms traceLaw
#print axioms thermodynamic
#print axioms projection
#print axioms unreachable
#print axioms twoKnobs
end Dark
