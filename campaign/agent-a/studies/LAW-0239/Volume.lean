import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Volume

theorem trace (f r m box t : ℝ) (hr : r=3*m*(f-1))
    (ht : -f*r+3*box+3*m*(f-1)^2=t) :
    3*(box-m*(f-1))=t := by
  rw [hr] at ht
  linarith

theorem stiffness (b m k : ℝ) (hk : 8*k=3*b*m) :
    2*k=3*b*m/4 := by linarith

-- y is the squared growth rate, k is squared wavenumber.
theorem jeansBound (y k m a c : ℝ) (_hy : 0 ≤ y) (hk : 0 < k)
    (hm : 0 < m) (ha : 0 < a) (hc : 0 ≤ c)
    (he : 3*(y+c-a)*(k+m+y)=a*k) : 3*y < 4*a := by
  by_contra! h
  have h1 : 0 ≤ 3*(y+c-a)-a := by linarith
  have h2 : 0 < k+m+y := by linarith
  nlinarith [mul_nonneg h1 h2.le, mul_pos ha (show 0 < m+y by linarith)]

theorem rootUnique (y z k m a : ℝ) (hy : 0 ≤ y) (hz : y < z)
    (hk : 0 < k) (hm : 0 < m) (ha : 0 < a) :
    (z-y)*((k+m+y)*(k+m+z)+a*k) > 0 := by
  exact mul_pos (sub_pos.mpr hz) (add_pos
    (mul_pos (by linarith) (by linarith)) (mul_pos ha hk))

theorem plateau (h a b x : ℝ) (_hb : 0 < b) (ha : 0 < a)
    (hx : 0 < x) (hh : 0 ≤ h)
    (eq : 1-3*h= -h*b^2-2*a*x) : 1 < 3*h := by
  nlinarith [mul_nonneg hh (sq_nonneg b), mul_pos ha hx]

theorem regional (a b c d : ℝ) :
    (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2=(a*d-b*c)^2 := by ring

theorem visibility (a b c d : ℝ) (h : a*d ≠ b*c) :
    (a*c+b*d)^2 < (a^2+b^2)*(c^2+d^2) := by
  linarith [regional a b c d, sq_pos_of_ne_zero (sub_ne_zero.mpr h)]

theorem thinning (rate e u v : ℝ) :
    (rate*e)*u*v=rate*(e*v)*u := by ring

theorem vacuumJump (d a b u v t : ℝ) (ha : d*a=4*(u+t))
    (hb : d*b=4*(v+t)) : d*(a-b)=4*(u-v) := by linarith

#print axioms trace
#print axioms stiffness
#print axioms jeansBound
#print axioms rootUnique
#print axioms plateau
#print axioms regional
#print axioms visibility
#print axioms thinning
#print axioms vacuumJump
end Volume

namespace Volume
theorem heating (mass2 b k slope2 rate : ℝ) (hb : b ≠ 0)
    (hk : 8*k = 3*b*mass2) (hs : 3*b*slope2 = 2*rate*k) :
    4*slope2 = rate*mass2 := by
  apply mul_left_cancel₀ hb
  linarith [congrArg (fun t : ℝ => rate*t) hk]

#print axioms heating
end Volume
