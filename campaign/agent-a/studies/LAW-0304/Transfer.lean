import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Transfer
open Finset
theorem atom (s a b : ℝ) (hs : 0 ≤ s) (ha : 0 < a) (hb : a ≤ b) :
    a/(a+s) ≤ b/(b+s) := by
  have p : 0 < b := ha.trans_le hb
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith
theorem mixture {n : ℕ} (s w : Fin n → ℝ) (hs : ∀ i, 0 ≤ s i)
    (hw : ∀ i, 0 ≤ w i) (a b : ℝ) (ha : 0 < a) (hb : a ≤ b) :
    ∑ i, w i * (a/(a+s i)) ≤ ∑ i, w i * (b/(b+s i)) := by
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (atom _ _ _ (hs i) ha hb) (hw i)
theorem fit (x y a b e : ℝ) (hx : 1129/1000 < x) (hy : y < 1087/1000)
    (ha : x-a ≤ e) (hb : b-y ≤ e) (hm : a ≤ b) : 21/1000 < e := by linarith
theorem uv (z u L : ℝ) (p : 0 < z) (q : z^2*u ≤ L) (h : L < z) :
    u < 1/z := by
  rw [lt_div_iff₀ p]
  apply (mul_lt_mul_left p).mp
  nlinarith [show z*(u*z)=z^2*u by ring]
theorem missing (x pole low high : ℝ) (h : x-pole-low < -(1/50))
    (p : 0 ≤ high) : x+1/50 < pole+low+high := by linarith
theorem nullMomentum (p : ℝ) : p^2-p^2=0 := by ring
theorem gram {n : ℕ} (s x y : Fin n → ℝ) :
    0 ≤ ∑ i, max (s i) 0 * ((x i)^2+(y i)^2) := by
  exact sum_nonneg fun i _ => mul_nonneg (le_max_right _ _) (add_nonneg (sq_nonneg _) (sq_nonneg _))
theorem paired (x : ℝ) : max x 0 - max (-x) 0 = x := by
  rcases le_total 0 x with h | h
  · rw [max_eq_left h, max_eq_right (by linarith : -x ≤ 0)]; ring
  · rw [max_eq_right h, max_eq_left (by linarith : 0 ≤ -x)]; ring
theorem golden (p : ℝ) (h : p^2=p+1) : (p^2+1)^2=5*p^2 := by
  rw [h]; nlinarith
theorem leakage (p : ℝ) (h : p^2=p+1) : (p/(p^2+1))^2=1/5 := by
  rw [div_pow,div_eq_div_iff (by positivity) (by norm_num)]
  linarith [golden p h]
theorem before (l : ℝ) (h : 5*(2*l-1)^2=9) : 1/5=l*(l-1) := by nlinarith
theorem afterCut (l : ℝ) (h : (2*l-1)^2=1) : l=0 ∨ l=1 := by
  have v : l*(l-1)=0 := by nlinarith
  rcases mul_eq_zero.mp v with t|t
  · exact Or.inl t
  · right; linarith
theorem matchG (b r k e : ℝ) (h : 0<b) (p : 0<r) (t : 0<k) (m : 0<e) :
    1/(2*k*b*r^2) = 1/(4*e) ↔ b=2*e/(k*r^2) := by
  rw [div_eq_div_iff (by positivity) (by positivity),eq_div_iff (by positivity)]
  constructor <;> intro he <;> linarith
theorem copies (e : ℝ) (h : 0<e) : 1/(4*(2*e)) < 1/(4*e) := by
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]; linarith
theorem overlap (d : ℝ) : 1-2*d+2*d^3-d^4=(1-d)^3*(1+d) := by ring
theorem overlapUnique (x y : ℝ) (h : (1-x)^3*(1+x)=(1-y)^3*(1+y))
    (a : 0 ≤ x) (b : x < y) (c : y ≤ 1) : False := by
  have u : 0 ≤ 1-y := by linarith
  have v : 0 < 1-x := by linarith
  have w : (1-y)^2 < (1-x)^2 := by nlinarith
  have z : 1-y^2 ≤ 1-x^2 := by nlinarith
  have m : (1-y)^2*(1-y^2)<(1-x)^2*(1-x^2) :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_left z (sq_nonneg _))
      (mul_lt_mul_of_pos_right w (by nlinarith))
  nlinarith
theorem scale (L T d : ℝ) (p : 0<L) : d/L^4*(L*T)^4=d*T^4 := by
  field_simp; ring
theorem mirror (e a b : ℝ) (p : 0<e) (m : e^2*a=4*b) :
    a=4*b/e^2 := by rw [eq_div_iff (by positivity),mul_comm]; exact m
end Transfer
#print axioms Transfer.atom
#print axioms Transfer.mixture
#print axioms Transfer.fit
#print axioms Transfer.uv
#print axioms Transfer.missing
#print axioms Transfer.nullMomentum
#print axioms Transfer.gram
#print axioms Transfer.paired
#print axioms Transfer.golden
#print axioms Transfer.leakage
#print axioms Transfer.before
#print axioms Transfer.afterCut
#print axioms Transfer.matchG
#print axioms Transfer.copies
#print axioms Transfer.overlap
#print axioms Transfer.overlapUnique
#print axioms Transfer.scale
#print axioms Transfer.mirror
