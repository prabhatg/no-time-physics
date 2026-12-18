import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
namespace Shear

-- X and Y unit vectors after an opposing half-angle tilt have dot product 2sc.
theorem metric (s c : ℝ) (h : s^2+c^2=1) :
    (c^2-s^2)^2+(2*s*c)^2=1 := by
  nlinarith [congrArg (fun r : ℝ => r^2) h]

-- Adding a commutator to the step has zero matrix element at equal eigenphase
-- once reduced to phases against an eigenbasis.
theorem commutator (w x y : ℝ) (h : x=y) :
    w*x-y*w=0 := by rw [h]; ring

-- Reduced spin projector trace at opposite longitudinal momenta.
theorem trace (a b d m n : ℝ)
    (h : a^2+b^2=1) (r : m^2+n^2=1) :
    (m^2+n^2*(b^2+a^2*d^2)) +
    (a^2*d^2*n^2 + 2*b^2*d^2*n^2 - b^2*n^2 + 2*d^2*m^2 - m^2)
    = 2*d^2 := by
  have p : m^2+n^2*(a^2+b^2)=1 := by rw [h];linarith
  nlinarith [congrArg (fun x : ℝ => 2*d^2*x) p]

theorem quarter (x d : ℝ) :
    (x/2)^2/(8*d)=(x^2/(8*d))/4 := by
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

-- cos E = n C, D = sin E. The normalized coin-lapse charge is below rest.
theorem lapse (m n c d : ℝ)
    (h : m^2+n^2=1) (e : d^2=1-n^2*c^2) (k : c^2<1) :
    (m*c)^2 < d^2 := by
  nlinarith [congrArg (fun x : ℝ => x*c^2) h]

-- Rest-calibrated step charge and coin charge differ off-axis.
theorem split (m c d : ℝ) (hm : 0<m) (hc : c<1) (hd : m<d) :
    m*c/d < d/m := by
  rw [div_lt_div_iff₀ (by linarith : 0<d) hm]
  nlinarith [mul_lt_mul_of_pos_left hc (sq_pos_of_pos hm)]

end Shear
#print axioms Shear.metric
#print axioms Shear.commutator
#print axioms Shear.trace
#print axioms Shear.quarter
#print axioms Shear.lapse
#print axioms Shear.split
