import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace Bridge
-- Static isotropic regular center, g normalized to Minkowski at origin.
theorem center (A B C a b u v w : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
 (cons : 2*w-4*v-2*u+A*(b-a)=0) :
 let R := -6*A+6*C-12*B
 let S := (R -12*u/a+12*(w-2*v)/b)/b^2
 let D := (3*A+6*u/a)/b^2
 R=b^2*S-2*b*(a-b)*D := by
 dsimp
 field_simp
 linear_combination -6*a^2*b^4*cons
theorem expanding (x dx y h : ℝ) (hy : y ≠ 0) (hh : h ≠ 0) :
 (4*x+dx+2*x*(h-y)/y)/(y*h) =
 (4*x+dx)/y^2-2/y*(1/h-1/y)*(x-(4*x+dx)/2) := by
 field_simp
 ring
theorem timeTrace (t p q d : ℝ) (ht : d=(t+p+q)/2) :
 3*(t+(p+q)/3)-4*d=t-p-q := by linarith
theorem single (t p s x y : ℝ)
 (hx : x=t+4*s/3) (hy : y=t+s) : 4*y-3*x-6*p=t-6*p := by linarith
theorem localChord (n b e v z y u : ℝ) (hn : n=2*v+4*z/3+4*y)
 (hb : b=3*u+4*y) (he : e=3*(v-2*u)+4*z) :
 3*n-3*b-e=3*(v-u) := by linarith
theorem volume (a b : ℝ) :
 4*(a+3*b-3-a*b^3)= -4*(3*(a-1)*(b-1)+3*(b-1)^2+
 3*(a-1)*(b-1)^2+(b-1)^3+(a-1)*(b-1)^3) := by ring
#print axioms center
#print axioms expanding
#print axioms timeTrace
#print axioms single
#print axioms localChord
#print axioms volume
end Bridge
