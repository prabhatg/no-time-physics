import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Rival
-- Eight original independent q³ha coefficient constraints in classify.log.
theorem necessity (A B C D E F K L U : ℝ)
  (r1 : 4*A+4*B+4*C+4*D+4*E+4*F+4*K+4*L+4*U = 0)
  (r2 : 4*A+2*C+2*K = 0) (r3 : 4*B+2*D+2*F = 0)
  (r4 : 4*B+2*C+4*D+2*F+L = 0) (r5 : 4*A+4*B+2*C+2*D+4*E+L = 0)
  (r6 : 4*A+2*C = 0) (r7 : 4*B+2*D = 0) (r8 : 4*C+4*D = 0) :
  B = -A ∧ C = -2*A ∧ D = 2*A ∧ E = 0 ∧ F = 0 ∧ K = 0 ∧ L = 0 ∧ U = 0 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith
-- Q=q², x=a·hq, y=q·a, t=tr h, z=q·hq
theorem sufficiency (Q x y t z : ℝ) :
  4*Q*x - 4*Q*t*y - 4*(y*z+Q*x) + 4*(y*z+t*Q*y) = 0 := by ring
def tt (A E K U d k u : ℝ) := A+E*d+K*k+U*u
theorem inversion (A E K U b c r s : ℝ)
  (ax : b = tt A E K U 0 0 0)
  (diag : c = tt A E K U 1 0 0)
  (cross : r = tt A E K U 0 (1/4) 0)
  (plus : s = tt A E K U (3/4) (1/4) (1/8)) :
  A=b ∧ E=c-b ∧ K=4*(r-b) ∧ U=8*(s-r)-6*(c-b) := by
  unfold tt at *
  refine ⟨?_,?_,?_,?_⟩ <;> linarith
theorem invisible (A E K U d : ℝ) : tt A E K U d 0 0 = tt A E 0 0 d 0 0 := by
  unfold tt
  ring
-- At fixed nonzero oblique momentum, projected offset in a spatial TT continuation.
theorem speed (A K p w : ℝ) (eqn : A*(p-w)+K*p/4=0) (hp : 0<p)
  (ha : 0<A) (hk : 0<K) : p<w := by
  by_contra! h
  have h1 := mul_nonneg ha.le (sub_nonneg.mpr h)
  have h2 := mul_pos hk hp
  linarith
theorem contact (r : ℝ) (hr : 0 < r) (goal : ℝ) :
  ∃ mu : ℝ, -r*mu=goal := by
  refine ⟨-(goal/r),?_⟩
  rw [neg_mul_neg, mul_div_cancel₀ _ hr.ne']
end Rival
#print axioms Rival.necessity
#print axioms Rival.sufficiency
#print axioms Rival.inversion
#print axioms Rival.invisible
#print axioms Rival.speed
#print axioms Rival.contact
