import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Gate
-- Branch assumptions are outputs of the physical reductions in exclusions.md.
inductive Mechanism (q p d : ℝ) : Prop where
  | cell (X u : ℝ) (h : 0 ≤ X) (k : X ≤ 1) (hu : 4 ≤ u)
      (eq : q = 3*(1-X)/2+X*u/4-1)
  | cone (n : ℝ) (h : 3/2 ≤ n) (eq : q = n-1)
  | white (bound : p ≤ 22000*(13/10^105 : ℝ))
  | particle (a j : ℝ) (pos : 0 < a) (future : 0 ≤ j) (balance : a*d = -j)

theorem cellBound (X u : ℝ) (h : 0 ≤ X) (hu : 4 ≤ u) :
    (1-X)/2 ≤ 3*(1-X)/2+X*u/4-1 := by nlinarith

theorem unionGate {q p d : ℝ} (h : Mechanism q p d) :
    0 ≤ q ∨ p < 3/10^100 ∨ d ≤ 0 := by
  cases h with
  | cell X u hx hk hu eq => left; linarith [cellBound X u hx hu]
  | cone n hn eq => left; linarith
  | white b => right; left; linarith
  | particle a j ha hj eq =>
    right; right
    by_contra! hp
    linarith [mul_pos ha hp]

theorem fixedFlux (a b x y c : ℝ) (ha : 0<a) (hb : 0<b)
    (h1 : a^3*x=c) (h2 : b^3*y=c) (hx : x<0) : y<0 := by
  have hw := mul_neg_of_pos_of_neg (pow_pos ha 3) hx
  by_contra! hy
  linarith [mul_nonneg (pow_pos hb 3).le hy]

-- Product measure under u=b*t*sqrt(L), x=sqrt(L); dL/√L cancels.
theorem change (x t b f s : ℝ) (hx : x≠0) (ht : t≠0) (hb : b≠0) :
    (s*f/x)*(2*x)/(b*t) = (2/b)*f*(s/t) := by field_simp; ring
theorem medianScale (b t u L r : ℝ) (hr : r≠0)
    (h : b^2*t^2*L=u^2) : b^2*(r*t)^2*(L/r^2)=u^2 := by
  rw [← h]; field_simp
  ring
theorem electronScale (b t u L e : ℝ) (he : e≠0)
    (h : b^2*t^2*L=u^2) : b^2*(t/e^2)^2*(L*e^4)=u^2 := by
  rw [← h]; field_simp
  ring
theorem normalization (Y S D : ℝ) (hy : Y≠0) : Y*S/(Y*D)=S/D := by
  exact mul_div_mul_left S D hy

-- q=hXc/m² and u=hXrec/m². Stable broken side requires hXc²≥4B.
theorem stiff (q r w : ℝ) (hr : 1/8 ≤ r) (hw : 1 ≤ w)
    (h : 4*(70/100)*r*w ≤ (25/100)*q) : 7/5 ≤ q := by
  nlinarith [mul_le_mul_of_nonneg_left hw (by linarith : 0≤r)]

theorem scaleX (x q z : ℝ) (hx : 0 ≤ x) (hq : 0 ≤ q)
    (hz : 1091^3/8 ≤ z) (h : x^2*(1+q*x)=z^2*(1+q)) :
    1091^2/4 ≤ x := by
  by_contra! k
  have hxx : x^2 < (1091^2/4:ℝ)^2 := by nlinarith
  have hxxx : x^3 < (1091^2/4:ℝ)^3 := by
    nlinarith [mul_lt_mul_of_pos_right hxx (show (0:ℝ)<1091^2/4 by norm_num),
      mul_le_mul_of_nonneg_left k.le (sq_nonneg x)]
  have hzz : (1091^3/8:ℝ)^2 ≤ z^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left (show x^3 ≤ z^2 by linarith) hq]
theorem chargeHeat (q x : ℝ) (hq : 7/5 ≤ q) (hx : 1091^2/4 ≤ x) :
    400000 < q*x := by nlinarith
theorem hot (u w : ℝ) (h : 400000 < u) (hp : 0 < w) (hw : w^2=1+u) :
    333/1000 < u/(4+3*u) ∧ 470 < (1+3*u/4)/w := by
  constructor
  · rw [lt_div_iff₀ (by linarith : 0 < 4+3*u)]; linarith
  · rw [lt_div_iff₀ hp]
    have hl : 632 < w := by nlinarith
    nlinarith
-- Global fixed-charge tangent with μ²=m²+hX*, h X*² =4B.
theorem tangent (n x m h y w B : ℝ) (hx : x≠0) (hb : h*y^2=4*B)
    (hw : w^2=m^2+h*y) :
    n^2/(2*x)+m^2*x/2+h*x^2/4+B-w*n =
    (n-w*x)^2/(2*x)+h*(x-y)^2/4 := by
  have b : B=h*y^2/4 := by linarith
  rw [b]; field_simp
  ring_nf
  nlinarith [congrArg (fun t : ℝ => t*x^3) hw]
end Gate
#print axioms Gate.cellBound
#print axioms Gate.unionGate
#print axioms Gate.fixedFlux
#print axioms Gate.change
#print axioms Gate.medianScale
#print axioms Gate.electronScale
#print axioms Gate.normalization
#print axioms Gate.stiff
#print axioms Gate.scaleX
#print axioms Gate.chargeHeat
#print axioms Gate.hot
#print axioms Gate.tangent
