import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Winding

-- χ T V = N/4 for N independent equilibrium half-charges.
theorem noise (g V tr chi N : ℝ) (hs : chi*tr*V=N/4) :
    2*g*chi*tr*V=N*(g/2) := by
  linear_combination (2*g)*hs

theorem modes (a b g k : ℝ) :
   ((-g*a+k*(b-a))+(-g*b+k*(a-b))= -g*(a+b)) ∧
   ((-g*a+k*(b-a))-(-g*b+k*(a-b))= -(g+2*k)*(a-b)) := by
  constructor <;> ring

theorem determinant (c u v : ℝ) :
    c*(c*(u^2+v^2)/2) - (c*(u+v)/2)^2 = c^2*(u-v)^2/4 := by ring

theorem ordered (x y u v : ℝ) (hx : x ≥ y) (hu : u ≥ v)
    (h : x+y=u+v) (h2 : x^2+y^2=u^2+v^2) : x=u ∧ y=v := by
  have hd : (x-y)^2=(u-v)^2 := by
    linear_combination 2*h2-(x+y+u+v)*h
  have he : x-y=u-v := by
    by_contra hne
    rcases lt_or_gt_of_ne hne with hl | hl
    · nlinarith [mul_pos (sub_pos.mpr hl) (show 0 < (u-v)+(x-y) by linarith)]
    · nlinarith [mul_pos (sub_pos.mpr hl) (show 0 < (u-v)+(x-y) by linarith)]
  constructor <;> linarith

-- p, q are inverse eigenvalues at the two gate rates.
theorem calibration (p q d a : ℝ) (hp : d*p=1+a) (hq : d*q=1+2*a) :
    d*(2*p-q)=1 ∧ d*(q-p)=a := by
  constructor <;> linarith

theorem spatial (D k x y : ℝ) (hk : 0 < k) (hx : 0 < x) (hy : 0 < y)
    (h1 : k*x^2=D) (h2 : k*y^2=D) : x=y := by
  have e : x^2=y^2 := mul_left_cancel₀ hk.ne' (h1.trans h2.symm)
  nlinarith

theorem ambiguity (D k x z : ℝ) (h : k*x^2=D) : k*(z*x)^2=z^2*D := by
  rw [← h]; ring

#print axioms noise
#print axioms modes
#print axioms determinant
#print axioms ordered
#print axioms calibration
#print axioms spatial
#print axioms ambiguity
end Winding
