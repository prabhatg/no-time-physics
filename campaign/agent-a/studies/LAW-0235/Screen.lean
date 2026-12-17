import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace Screen
theorem trace (X P a b : ℝ) :
 b^2*(X-3*P)-2*b*(a-b)*((X+3*P)/2)-3*(a+3*b-4) =
 12-3*a-9*b+b*(2*b-a)*X-3*a*b*P := by ring
theorem split (a b c u v : ℝ) (hb : b ≠ 0) (ha : a ≠ 0) :
 b*(2*b-a)*(c*(1/b^3+u-2))-3*a*b*(c*(2-1/(a*b^2)-v)) =
 c*((5*b-a)/b^2+b*((2*b-a)*(u-2)+3*a*(v-2))) := by
 field_simp
 ring
theorem smallRadius (b a : ℝ) (hb : 0<b) (ha : 1/2≤a) :
 (5*b-a)/b^2 ≤ 25/2 := by
 apply (div_le_iff₀ (sq_pos_of_pos hb)).2
 nlinarith [sq_nonneg (5*b-1)]
theorem centerCeiling (b a c u v T : ℝ)
 (ha : 1/2≤a) (hb : 0<b) (hc : 0<c) (hc' : c<9/1000)
 (hu : u≤25/2) (hv : v≤33)
 (ht : T=12-3*a-9*b+c*(u+b*v)) : T<11-8*b := by
 have hh : u+b*v ≤ 25/2+b*33 := by nlinarith
 have hh' := mul_le_mul_of_nonneg_left hh hc.le
 nlinarith [mul_lt_mul_of_pos_right hc' (show 0 < 25/2+b*33 by linarith)]
theorem barrier (b T : ℝ) (hb : 0<b) (h : T < 11-8*b) (hn : 0≤T) :
 b<2 ∧ T<11 := by constructor <;> linarith
theorem bianchi (a t b l j g s : ℝ)
 (ha : a*(g-l)+2*(s-b*j)=(t-a)*l+2*(t-b)*j) :
 a*g+2*s=t*(l+2*j) := by linear_combination ha
theorem diffSquares (U V h f : ℝ)
 (hu : U^2=1-h) (hv : V^2=1-f) :
 (V-U)*(V+U)=h-f := by linear_combination hv-hu
theorem radial (A b a D h x y P : ℝ)
 (eq : h+P+3-a-2*b = a*b*D*(x+y)+A*(h-b^2*x)) :
 (A-1)*h = P+3-a-2*b+(A*b^2-a*b*D)*x-a*b*D*y := by
 linear_combination -eq
theorem radialSplit (A b a D c i u v : ℝ) (hb : b≠0) (ha : a≠0) :
 (A*b^2-a*b*D)*(c/3*(i/b^3+u))-a*b*D*(c*(2-1/(a*b^2)-v)) =
 c*(((A*i/3+D)*b-a*D*i/3)/b^2+b*((A*b-a*D)*u/3+a*D*(v-2))) := by
 field_simp
 ring
theorem quadratic (b f g : ℝ) (hb : 0<b) (hf : f≤174/100) (hg : 28/100≤g) :
 (f*b-g)/b^2 ≤ 3 := by
 apply (div_le_iff₀ (sq_pos_of_pos hb)).2
 nlinarith [sq_nonneg (b-29/100)]
theorem shell (b L A P a j E : ℝ)
 (h : A*(L+j*b-1)=P+3-a-2*b+E)
 (hL : 0≤L) (hb : 0<b) (ha : 9/10≤a)
 (h1 : 96/100≤A) (h2 : A≤104/100) (hj : 97/100≤j)
 (hp : P≤3/100*L) (he : E≤27/1000+68/1000*b) :
 93/100*L≤32/10-28/10*b := by
 have hj' : 93/100 ≤ A*j := by nlinarith
 nlinarith [mul_le_mul_of_nonneg_right hj' hb.le, mul_le_mul_of_nonneg_right h1 hL]
theorem shellBound (b L : ℝ) (hb : 0<b) (hL : 0≤L)
 (hs : 93/100*L≤32/10-28/10*b) : b<2 ∧ L<7/2 := by
 constructor <;> linarith
theorem compactness (G R m T w : ℝ) (hG : 0<G) (hR : 0<R) (hm : 0<m)
 (h : T*(m*R)^2=6*G*(1-3*w)) (ht : T<11) (hw : w≤1/100) :
 582/100*G < 11*(m*R)^2 := by
 nlinarith [mul_lt_mul_of_pos_right ht (sq_pos_of_pos (mul_pos hm hR)),
            mul_le_mul_of_nonneg_left hw hG.le]
theorem weak (b X P T : ℝ)
 (h : T/3+b-1=2-2*b+(2*b^2-b)*(X/3)-b*P) :
 T=9*(1-b)+(2*b^2-b)*X-3*b*P := by linear_combination 3*h
theorem gamma (p : ℝ) (hp : p≠4) :
 (2+p)/(4-p)-1 = -2*(1-p)/(4-p) := by
 have h : 4-p≠0 := by intro he; exact hp (sub_eq_zero.mp he).symm
 field_simp
 ring
#print axioms trace
#print axioms split
#print axioms smallRadius
#print axioms centerCeiling
#print axioms barrier
#print axioms bianchi
#print axioms diffSquares
#print axioms radial
#print axioms radialSplit
#print axioms quadratic
#print axioms shell
#print axioms shellBound
#print axioms compactness
#print axioms weak
#print axioms gamma
end Screen

namespace Screen
theorem forceGap (d L c B E : ℝ) (hd : 0<d) (hc : 0<c) (hc' : c<9/1000)
    (hb : B≤10) (he : E≤0) (eq : 3*L=9*d+c*(d*B+E)) :
    33*L<100*d := by
  have hb' : d*B+E≤10*d := by nlinarith
  have hu := mul_le_mul_of_nonneg_left hb' hc.le
  have hh := mul_lt_mul_of_pos_right hc' hd
  nlinarith
theorem opticalGap (d L : ℝ) (hl : 0<L) (hd : 33*L<100*d) :
    2/(1+d/L)-1 < 504/1000 := by
  have ht : 33/100 < d/L := by
    apply (lt_div_iff₀ hl).2
    linarith
  rw [sub_lt_iff_lt_add]
  apply (div_lt_iff₀ (by linarith : 0<1+d/L)).2
  linarith
theorem radiusMap (u v s t L : ℝ) (hu : 0<u) (hv : 0<v)
    (hs : 0<s) (ht : t<0) (hl : 0<L) :
    0 < (1+3*L*s/u)/u ∧ 0 < v/u*(1+3*L*(s/u-t/v)) := by
  have hp := div_pos hs hu
  have hn := div_neg_of_neg_of_pos ht hv
  have hz : 0<s/u-t/v := by linarith
  constructor <;> positivity
#print axioms forceGap
#print axioms opticalGap
#print axioms radiusMap
end Screen
