import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RepairSky

noncomputable def constraint (y v h r : ℝ) := (1+y)*h^2 + h*v - r - y^2/4

theorem propagation (y v h r t : ℝ) :
    v*h^2 + (2*(1+y)*h+v)*(y/2-2*h^2)
    + h*(-3*h*v-y+t*r) + (4-t)*h*r - y*v/2 =
    -4*h*constraint y v h r := by
  unfold constraint
  ring

theorem expandingSimple (y v h r : ℝ) (hp : 0 < 1+y) (hh : 0 < h)
    (hr : 0 < r) (hc : constraint y v h r = 0) :
    0 < 2*(1+y)*h+v := by
  unfold constraint at hc
  have hpos := mul_pos hp (sq_pos_of_pos hh)
  have aux : 0 < (2*(1+y)*h+v)*h := by
    nlinarith [sq_nonneg y]
  exact pos_of_mul_pos_left aux hh.le

theorem matched (y h : ℝ) (hh : h ≠ 0) :
    constraint y ((y^2/4-h^2*y)/h) h (h^2) = 0 := by
  unfold constraint
  field_simp
  ring

theorem accelerationSplit (y h : ℝ) (hy : 0 < y) :
    -2*h^2 < y/2-2*h^2 := by linarith

theorem noStationaryZero (r t h : ℝ) (hr : 0 < r) (ht : 0 < t) :
    0 < -3*h*0 - 0 + t*r := by simpa using mul_pos ht hr

#print axioms propagation
#print axioms expandingSimple
#print axioms matched
#print axioms accelerationSplit
#print axioms noStationaryZero

end RepairSky
