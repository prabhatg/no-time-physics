import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace Moving
theorem mixed (A B d t : ℝ) :
 1+A*(d+t)+B*d*t=(1+2*A*d+B*d^2)+(t-d)*(A+B*d) := by ring
theorem trace (d t A B : ℝ) :
 (2*d+A*d^2+t*(1+2*A*d+B*d^2))-(3*d+3*A*d^2+B*d^3) =
 (t-d)*(1+2*A*d+B*d^2) := by ring
theorem boost (J j v : ℝ) (hj : J ≠ 0) (he : 3*J*(v+j)=0) : j= -v := by
 have hx := (mul_eq_zero.mp he).resolve_left (mul_ne_zero (by norm_num) hj)
 linarith
theorem curvature (W J b X D Q R : ℝ) (hb : b ≠ 0)
 (hx : b*X=6*Q) (hd : b*D=3*R) (he : J*R=2*W*Q) : J*D=W*X := by
 apply mul_left_cancel₀ hb
 linear_combination J*hd-W*hx+3*he
theorem fold (J W X h θ : ℝ) (hw : W=J+h*X) (he : θ*J=2*W) :
 2*h*X=(θ-2)*J := by linarith
theorem drift (J X h θ : ℝ) (hj : 0<J) (hx : 0<X) (ht : θ<2)
 (he : 2*h*X=(θ-2)*J) : h<0 := by
 by_contra! hn
 nlinarith [mul_pos_of_neg_of_neg (sub_neg.mpr ht) (neg_neg_of_pos hj), mul_nonneg hn hx.le]
theorem gradient (X h B θ : ℝ) (hx : 0<X) (hh : h<0) (ht : 1≤θ)
 (hg : 0<(1-θ)*X+B*h) : B<0 := by
 by_contra! hb
 nlinarith [mul_nonpos_of_nonpos_of_nonneg hh.le hb, mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ht) hx.le]
theorem coldRoot (A B d t : ℝ) (he : 2*(1+A*(d+t)+B*d*t)=1+2*A*d+B*d^2) :
 1+2*A*t+B*t^2=B*(d-t)^2 := by linear_combination he
theorem forbiddenColdLapse (A B d t : ℝ) (hb : B<0) (ht : 0≤1+2*A*t+B*t^2)
 (he : 1+2*A*t+B*t^2=B*(d-t)^2) : d=t := by
 by_contra hh
 have hp := mul_neg_of_neg_of_pos hb (sq_pos_of_ne_zero (sub_ne_zero.mpr hh))
 linarith
theorem eliminateOther (H κ g a b D E : ℝ)
 (hr : b*D=g) (he : E*(g+κ)=κ*g)
 (ha : a*b*(D-H)=κ*(2*a*b-a-b)) (hg : g+κ≠0)
 (hs : g=H) (hb : b≠0) : a*(D-H)=E*(a-1) := by
 apply mul_left_cancel₀ (mul_ne_zero hb hg)
 linear_combination g*ha + a*κ*hr - b*(a-1)*he + a*b*κ*hs
theorem convex (u v x y z : ℝ) (hu : 0<u) (hv : 0≤v) (hxy : x≤y)
 (he : (u+v)*z=u*y+v*x) : x≤z ∧ z≤y := by
 constructor
 · by_contra! h
   nlinarith [mul_lt_mul_of_pos_left h (show 0<u+v by linarith),mul_le_mul_of_nonneg_left hxy hu.le]
 · by_contra! h
   nlinarith [mul_lt_mul_of_pos_left h (show 0<u+v by linarith),mul_le_mul_of_nonneg_left hxy hv]
theorem radiationNull (J X h : ℝ) (hx : 0<X) (he : 2*J=2*(J+h*X)) : h=0 := by
 have h0 : h*X=0 := by linarith
 exact (mul_eq_zero.mp h0).resolve_right hx.ne'
theorem finitePatch (R s t g f x y : ℝ) (ht : 0≤t) (hf : g≤f)
 (hx : -R*s≤x) (hy : y≤R*s) (hi : f*t=y-x) :
 g*t≤2*R*s := by nlinarith [mul_le_mul_of_nonneg_right hf ht]
theorem span (g t R s : ℝ) (ht : 0<t) (hg : 2/5≤g) (hs : 0≤R) (hb : s≤1)
 (hi : g*t≤2*R*s) : t≤5*R := by
 nlinarith [mul_le_mul_of_nonneg_left hb hs,mul_le_mul_of_nonneg_right hg ht.le]
theorem sound (x k : ℝ) (hx : 0<x) (hk : 0<k) :
 0<x/(x+k) ∧ x/(x+k)<1 := by
 constructor
 · positivity
 · apply (div_lt_one (by positivity : 0<x+k)).2
   linarith
#print axioms mixed
#print axioms trace
#print axioms boost
#print axioms curvature
#print axioms fold
#print axioms drift
#print axioms gradient
#print axioms coldRoot
#print axioms forbiddenColdLapse
#print axioms eliminateOther
#print axioms convex
#print axioms radiationNull
#print axioms finitePatch
#print axioms span
#print axioms sound
end Moving
