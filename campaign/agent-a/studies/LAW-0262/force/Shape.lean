import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Shape
theorem scale (k x f g : ℝ) (h : f = k*x) (t : g = k*f) : g = k^2*x := by
  rw [t,h]; ring

theorem static (a b c w : ℝ) (h : (b-a)*w = c-a) :
    (1-w)*a+w*b=c := by linear_combination h

theorem trace (a b c r d : ℝ) (h : c^2*r^2=(c-a)*(b-c)) (t : c^2*d=a*b) :
    c*(c+c*(r^2+d))=c*(a+b) := by linear_combination h+t

theorem volume (c r d : ℝ) :
    c*(c*(r^2+d))-(-c*r)^2=c^2*d := by ring

theorem isolate (q a b : ℝ) (h : q^2-(a+b)*q+a*b=0) :
    q=a ∨ q=b := by
  have z : (q-a)*(q-b)=0 := by linear_combination h
  simpa [sub_eq_zero] using mul_eq_zero.mp z

theorem weights (a b c w : ℝ) (h : (b-a)*w=c-a) (l : a<c) (r : c<b) :
    0<w ∧ w<1 := by
  have p : 0 < b-a := by linarith
  constructor
  · by_contra! u; nlinarith [mul_nonpos_of_nonneg_of_nonpos p.le u]
  · by_contra! u; nlinarith [mul_le_mul_of_nonneg_left u p.le]

theorem variance (a b c w : ℝ) (h : (b-a)*w=c-a) :
    (1-w)*a^2+w*b^2-c^2=(c-a)*(b-c) := by
  linear_combination (a+b)*h

theorem rank (x y t z : ℝ) :
    (x+y)*(x*t^2+y*z^2)-(x*t+y*z)^2=x*y*(t-z)^2 := by ring

theorem strictRank (x y t z : ℝ) (h : 0<x) (k : 0<y) (s : t<z) :
    0<(x+y)*(x*t^2+y*z^2)-(x*t+y*z)^2 := by
  rw [rank]
  exact mul_pos (mul_pos h k) (sq_pos_of_ne_zero (sub_ne_zero.mpr s.ne))

theorem offset (x y t z b : ℝ) :
    (b+x+y)-(b+x*t+y*z)=x*(1-t)+y*(1-z) := by ring

theorem noise (a b c x y z : ℝ) :
    (a+x)*(c+z)-(b+y)^2-(a*c-b^2)=a*z+c*x-2*b*y+x*z-y^2 := by ring

theorem one (x t : ℝ) : x*(x*t^2)-(x*t)^2=0 := by ring

theorem box (x y p : ℝ) (h : 0≤x) (k : 0≤y) (s : p≤1) :
    x^2+y^2+2*p*x*y≤(x+y)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr s) (mul_nonneg h k)]

theorem matched (f g k n : ℝ) (h : g=k*f) (u : n=k^2) :
    g^2=n*f^2 := by rw [h,u];ring
theorem insensitive (g f j H m c a n : ℝ) (prod : g^4*f^4=H*j^4)
    (mass : m*n = f^2*c) (t : a=g^4*m^2) : a*n^2=H*j^4*c^2 := by
  rw [t, ← prod]
  linear_combination g^4*(m*n + f^2*c)*mass

theorem photon (a b t : ℝ) :
    (a+t*b)^2+(b-t*a)^2=(1+t^2)*(a^2+b^2) := by ring

end Shape
#print axioms Shape.scale
#print axioms Shape.static
#print axioms Shape.trace
#print axioms Shape.volume
#print axioms Shape.isolate
#print axioms Shape.weights
#print axioms Shape.variance
#print axioms Shape.rank
#print axioms Shape.strictRank
#print axioms Shape.offset
#print axioms Shape.noise
#print axioms Shape.one
#print axioms Shape.box
#print axioms Shape.matched
#print axioms Shape.insensitive
#print axioms Shape.photon
