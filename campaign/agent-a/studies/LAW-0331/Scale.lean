import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Scale
variable (t v m d a u b k r q x y z h s L E : ℝ)

theorem supports (zero : u+a+d+b=0) (bal : v+a-d=0) :
    2*d=v-u-b ∧ 2*a= -(v+u+b) := by constructor <;> linarith

theorem response (zero : (t+v+m)+a+d+b=0) (bal : v-t+a-d=0)
    (hk : k=2*t+2*d-q) : k= -m-b-q := by linarith

-- Trial-state variational upper bound after multiplying the total energy by L.
theorem massless_global (zero : t+v+a+d=0) (bal : v-t+a-d=0)
    (trial : L*E ≤ t+L^2*v+a*L^2+d) (hL : 0<L) : E ≤ 0 := by
  have av : a+v=0 := by linarith
  have td : t+d=0 := by linarith
  have p : L*E ≤ 0 := by
    calc
      L*E ≤ t+L^2*v+a*L^2+d := trial
      _ = (t+d)+L^2*(a+v) := by ring
      _ = 0 := by rw [av,td];ring
  exact nonpos_of_mul_nonpos_right p hL
theorem stationary_min (h1 : 0 < k) (h2 : 0 < m)
    (zero : k*x^2+m*y^2=0) : x=0 ∧ y=0 := by
  have a1 : k*x^2=0 := by nlinarith [mul_nonneg h1.le (sq_nonneg x),mul_nonneg h2.le (sq_nonneg y)]
  have a2 : m*y^2=0 := by linarith
  constructor
  · exact sq_eq_zero_iff.mp ((mul_eq_zero.mp a1).resolve_left h1.ne')
  · exact sq_eq_zero_iff.mp ((mul_eq_zero.mp a2).resolve_left h2.ne')
theorem offset :
    L*b-b*L^2/2-b/2= -b*(L-1)^2/2 := by ring
theorem jet_shift : (x+3*b)+3*(k-b)=x+3*k := by ring
theorem four_lengths :
    let f := fun w : ℝ => a*w^2+b*w+d+x*(w-1)^3
    f (1+2*h)-f (1-2*h)-2*(f (1+h)-f (1-h))=12*x*h^3 := by
  dsimp
  ring
theorem calibration_rival (h1 : 0 < k) (h2 : k<d) : 0<d-(2*k)/2 ∧ k-2*k<0 := by
  constructor <;> linarith
theorem mass_square (E0 : E^2=t^2+m^2) (EL : r^2=t^2+m^2*L^2) :
    -2*E*r+(2*t^2+m^2)+m^2*L^2=(r-E)^2 := by
  linear_combination -E0-EL
theorem charged_polynomial :
    u*(u+1)*(64+(u+1)^2)-64*(u+2)^2=u*(u+1)^3-64*(3*u+4) := by ring
theorem cross_bracket :
    (5:ℝ)*6^3-64*(3*5+4)<0 ∧ (0:ℝ)<6*7^3-64*(3*6+4) := by norm_num
theorem unique_cross (p : 0 < x) (g : x<y)
    (j : x*(x+1)^3=64*(3*x+4)) (l : y*(y+1)^3=64*(3*y+4)) : False := by
  have pos : 0<y := by linarith
  have inc : (x+1)^3 < (y+1)^3 := by
    apply pow_lt_pow_left₀ <;> linarith
  have e := mul_lt_mul_of_pos_left inc (mul_pos p pos)
  nlinarith [congrArg (fun t : ℝ => y*t) j,congrArg (fun t : ℝ => x*t) l]
theorem nonnegative_budget (c : 0≤x*y-z^2)
    (a1 : 0<y) : 0 ≤ x-z^2/y := by
  apply sub_nonneg.mpr
  exact (div_le_iff₀ a1).mpr (by linarith)
theorem projection (q0 : v*q=d) :
    u-2*s*d+s^2*v=(u-q*d)+v*(s-q)^2 := by rw [←q0];ring
theorem alias_count (hg : x≠0) : (a/x)*(x*t)=a*t := by field_simp;ring
end Scale
#print axioms Scale.supports
#print axioms Scale.response
#print axioms Scale.massless_global
#print axioms Scale.stationary_min
#print axioms Scale.offset
#print axioms Scale.jet_shift
#print axioms Scale.four_lengths
#print axioms Scale.calibration_rival
#print axioms Scale.mass_square
#print axioms Scale.charged_polynomial
#print axioms Scale.cross_bracket
#print axioms Scale.unique_cross
#print axioms Scale.nonnegative_budget
#print axioms Scale.projection
#print axioms Scale.alias_count
