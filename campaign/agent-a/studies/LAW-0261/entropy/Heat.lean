import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Heat

-- Energy and entropy carry common normalization factors pi^2/30 and 2 pi^2/45.
theorem remainder (x z : ℝ) :
    3*(z^4-x^4)-4*x*(z^3-x^3)=(z-x)^2*(2*z^2+(z+x)^2) := by ring

theorem tangent (x z a : ℝ) (ha : 0 ≤ a) :
    4*x*(a*(z^3-x^3)) ≤ 3*(a*(z^4-x^4)) := by
  have h : 0 ≤ a*((z-x)^2*(2*z^2+(z+x)^2)) := by positivity
  rw [← remainder] at h
  linarith

-- Holding total entropy fixed, uniform temperatures minimize radiation.
theorem floor (x y t a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hs : a*x^3 + b*y^3 = (a+b)*t^3) :
    (a+b)*t^4 ≤ a*x^4+b*y^4 := by
  have h := congrArg (fun z : ℝ => 4*t*z) hs
  dsimp at h
  linarith [tangent t x a ha,tangent t y b hb]

-- Move d from the neutrinos y to photons x at given comoving entropy.
theorem lower (x y X Y a b d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : a*(X^3-x^3)=d) (hy : b*(Y^3-y^3)= -d) :
    4*(x-y)*d ≤ 3*(a*(X^4-x^4)+b*(Y^4-y^4)) := by
  have h := tangent x X a ha
  have k := tangent y Y b hb
  rw [hx] at h
  rw [hy] at k
  linarith

theorem upper (x y X Y a b d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : a*(X^3-x^3)=d) (hy : b*(Y^3-y^3)= -d) :
    3*(a*(X^4-x^4)+b*(Y^4-y^4)) ≤ 4*(X-Y)*d := by
  have h := lower X Y x y a b (-d) ha hb (by linarith) (by linarith)
  linarith

theorem heating (x y X Y a b d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : a*(X^3-x^3)=d) (hy : b*(Y^3-y^3)= -d)
    (hot : y < x) (shift : 0 < d) :
    a*x^4+b*y^4 < a*X^4+b*Y^4 := by
  linarith [lower x y X Y a b d ha hb hx hy, mul_pos (sub_pos.mpr hot) shift]

theorem calibration (a b T p q x : ℝ)
    (ha : a*p^3=T) (hb : b*q^3=x^3*T) :
    b*q^3=x^3*(a*p^3) := by rw [ha,hb]

end Heat
#print axioms Heat.remainder
#print axioms Heat.tangent
#print axioms Heat.floor
#print axioms Heat.lower
#print axioms Heat.upper
#print axioms Heat.heating
#print axioms Heat.calibration
