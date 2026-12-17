import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
namespace Bridge

theorem sameCoefficient (A B b : ℝ) :
 (1+2*A*(b-1)+B*(b-1)^2) - 2*b*(A+B*(b-1))+B*b^2=1-2*A+B := by ring

theorem cold (a b B X J C : ℝ) (bal : 2*(b-a)*X=J)
 (id : J-2*b*X+B*b^2=C) (ha : 0<a) (hb : 0<b) (hx : 0<X) (hB : B<0) :
 C=B*b^2-2*a*X ∧ C<0 := by
 have hh : C=B*b^2-2*a*X := by linarith
 exact ⟨hh, by linarith [mul_pos ha hx,mul_neg_of_neg_of_pos hB (sq_pos_of_pos hb)]⟩

theorem pressure (a b B X J C t : ℝ) (bal : 2*(b-a)*X=(2-t)*J)
 (id : J-2*b*X+B*b^2=C) (hb : 0<b) (hx : 0<X) (hB : B<0)
 (ht : t<2) (gap : (t-1)*b≤a) : C<0 := by
 have hh : (2-t)*C=(2-t)*B*b^2+2*X*((t-1)*b-a) := by
   linear_combination -(2-t)*id-bal
 have hn := mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg (sub_pos.mpr ht) hB) (sq_pos_of_pos hb)
 have hz := mul_nonpos_of_nonneg_of_nonpos hx.le (sub_nonpos.mpr gap)
 by_contra! h
 linarith [mul_nonneg (sub_pos.mpr ht).le h]

theorem scale (C L B y : ℝ) (hc : C<0) (hB : B<0) (hy : 0<y)
 (vec : 0<C*y^2+2*L*y+B) :
 0<L ∧ -B<2*L*y ∧ (-C)*y<2*L := by
 have hn := mul_neg_of_neg_of_pos hc (sq_pos_of_pos hy)
 have hp : 0<L := by
   by_contra! hz
   nlinarith [mul_nonpos_of_nonpos_of_nonneg hz hy.le]
 refine ⟨hp,by linarith,?_⟩
 by_contra! hz
 nlinarith [mul_le_mul_of_nonneg_right hz hy.le]

theorem monotoneBound (C L B u y : ℝ) (hu : y<u)
 (hj : 0<C*y^2+2*L*y+B) (hr : C*u^2+2*L*u+B=0)
 (hc : C<0) :
 C*y^3+3*L*y^2+3*B*y < C*u^3+3*L*u^2+3*B*u := by
 have eq : 2*(C*u^3+3*L*u^2+3*B*u-(C*y^3+3*L*y^2+3*B*y)) =
   (u-y)*(3*(C*y^2+2*L*y+B)+3*(C*u^2+2*L*u+B)-C*(u-y)^2) := by ring
 have h := mul_neg_of_neg_of_pos hc (sq_pos_of_pos (sub_pos.mpr hu))
 have hb : 0<3*(C*y^2+2*L*y+B)+3*(C*u^2+2*L*u+B)-C*(u-y)^2 := by linarith
 linarith [mul_pos (sub_pos.mpr hu) hb]

theorem growthCap (H X F c y lo : ℝ) (hx : X=3*y^2*H^2) (hl : 0<lo)
 (hy : lo<y) (ht : X≤2*c*F) : 3*lo^2*H^2 ≤ 2*c*F := by
 have h : lo^2 ≤ y^2 := by nlinarith
 nlinarith [mul_le_mul_of_nonneg_right h (sq_nonneg H)]

#print axioms sameCoefficient
#print axioms cold
#print axioms pressure
#print axioms scale
#print axioms monotoneBound
#print axioms growthCap
end Bridge
