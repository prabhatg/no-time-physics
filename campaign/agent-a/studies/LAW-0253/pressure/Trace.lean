import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Trace
theorem signedDrift (x v h f g : ℝ) :
    2*x*(v-g)+2*v*(-x-3*h*v)+3*((x+f)/2-2*h^2)*x*v+
    3*h*((v-g)*v+x*(-x-3*h*v))-3*x^2*(v-g)/2-
    3*g*x^2/4-3*f*x*(v-g)/2+
    3*h*(x^2+v^2+3*h*x*v-x^3/2-3*f*x^2/4) =
    -6*h^2*x*v-3*h*x^3/2-9*h*f*x^2/4-g*(2*x+3*h*v-3*x^2/4-3*f*x/2) := by ring

theorem radius (x v h g : ℝ) :
  x*(v-g)+v*(-x-3*h*v) = -3*h*v^2-x*g := by ring

theorem sourceBalance (y v h f : ℝ) :
  v*h^2+2*(1+y)*h*(y/2-2*h^2)+(y/2-2*h^2)*v+
  h*(f-y-3*h*v)-y*v/2 =
  h*(f-4*((1+y)*h^2+h*v-y^2/4)) := by ring

theorem damping (x v c s h f u : ℝ) :
  (f-x-3*h*v)*c-v*s+v*s+(x+u)*c=(f+u-3*h*v)*c := by ring

theorem tilted (x v : ℝ) : - (x^2+v^2) ≤ 2*x*v ∧ 2*x*v ≤ x^2+v^2 := by
 constructor <;> nlinarith [sq_nonneg (x+v),sq_nonneg (x-v)]

theorem pressureRange (x v h f : ℝ)
    (hh : 0≤h) (hu : h≤19/100) (hx : -8/100 ≤ x) (hf : -1/10000 ≤ f)
    (hxx : x≤8/100) (hff : f≤1/10000) :
    67/100*(x^2+v^2)≤ x^2+v^2+3*h*x*v-x^3/2-3*f*x^2/4 ∧
    x^2+v^2+3*h*x*v-x^3/2-3*f*x^2/4 ≤ 133/100*(x^2+v^2) := by
 have ht := tilted x v
 have a := mul_le_mul_of_nonneg_left ht.1 hh
 have b := mul_le_mul_of_nonneg_left ht.2 hh
 have c := mul_le_mul_of_nonneg_right hu (add_nonneg (sq_nonneg x) (sq_nonneg v))
 constructor <;> linarith [mul_le_mul_of_nonneg_right hx (sq_nonneg x),
  mul_le_mul_of_nonneg_right hxx (sq_nonneg x),
  mul_le_mul_of_nonneg_right hf (sq_nonneg x), mul_le_mul_of_nonneg_right hff (sq_nonneg x),
  sq_nonneg x,sq_nonneg v]

theorem entropy (b f : ℝ) :
  4*b = (4*b-f)+f := by ring

theorem slow (s : ℝ) :
  1-3*s^2+2*s^3=(1-s)^2*(1+2*s) := by ring
#print axioms signedDrift
#print axioms radius
#print axioms sourceBalance
#print axioms damping
#print axioms tilted
#print axioms pressureRange
#print axioms entropy
#print axioms slow
end Trace
