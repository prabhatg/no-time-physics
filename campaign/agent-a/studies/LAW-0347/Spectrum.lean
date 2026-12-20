import Mathlib

/- Algebraic gates for LAW-0347. Real numbers, ordinary dimensionless momenta. -/
namespace L347
open Finset

theorem secant (a b s c w : ℝ) (ha : 0 < a) (hb : a < b) (hs : 0 ≤ s) :
    a*b*((1/a+w/(a+s)+c)-(1/b+w/(b+s)+c))/(b-a)-1 =
      w*a*b/((a+s)*(b+s)) := by
  have : 0 < b := by linarith
  have h1 : 0 < b-a := by linarith
  have h2 : 0 < a+s := by linarith
  have h3 : 0 < b+s := by linarith
  field_simp
  ring

theorem poleStep (a s : ℝ) (ha : 0 < a) (hs : 0 ≤ s) :
    2*a^2/((a+s)*(2*a+s)) * (4*(a+s)/(4*a+s)) =
      8*a^2/((2*a+s)*(4*a+s)) := by
  have h1 : 0 < a+s := by linarith
  have h2 : 0 < 2*a+s := by linarith
  have h3 : 0 < 4*a+s := by linarith
  field_simp
  ring

theorem spinGap (x y u : ℝ) (hu : 0 ≤ u) (h : y = 4*x/3+2*u) :
    4*x ≤ 3*y := by linarith

theorem robust (x y v e : ℝ) (h : 4*x ≤ 3*y)
    (hx : v-e ≤ x) (hy : y ≤ v+e) : v ≤ 7*e := by linarith

theorem improved (s : ℝ) (hs : 0 < s) :
    3*s^2-(3*s)^2/2 < 0 ∧ 3*s^2-(3*s)^2/3 = 0 := by
  constructor
  · nlinarith [sq_pos_of_pos hs]
  · ring

theorem polyDivide (z s : ℝ) :
    z^4 = (z+s)*(z^3-z^2*s+z*s^2-s^3)+s^4 := by ring

theorem ratioNext (a s : ℝ) (r : ℝ) (hr : (4*a+s)*r = 4*(a+s)) :
    (8*a+s)*2*(r+2) = 4*(2*a+s)*(7-r) := by
  linear_combination 6*hr

noncomputable def H (r : ℝ) := 2*r*(r+2)/(7-r)

theorem tangent (r q : ℝ) (hr : r ≤ 4) (hq : q ≤ 4) :
    0 ≤ (7-q)^2*(H r-H q) - (126-2*(7-q)^2)*(r-q) := by
  have hp : 0 < 7-r := by linarith
  have hq' : 0 < 7-q := by linarith
  have id : (7-q)^2*(H r-H q) - (126-2*(7-q)^2)*(r-q) =
      126*(r-q)^2/(7-r) := by
    unfold H
    field_simp
    ring
  rw [id]
  positivity

theorem chord (r : ℝ) (lo : 1 ≤ r) (hi : r ≤ 4) :
    H r ≤ 5*r-4 := by
  unfold H
  rw [div_le_iff₀ (by linarith : 0 < 7-r)]
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]

theorem mixture {n : ℕ} (w r : Fin n → ℝ) (q : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hr : ∀ i, r i ≤ 4) (hq : q ≤ 4)
    (hn : ∑ i, w i = 1) (hm : ∑ i, w i*r i = q) :
    H q ≤ ∑ i, w i * H (r i) := by
  let d := 126-2*(7-q)^2
  have b : (7-q)^2 * H q - d*q ≤ (7-q)^2 * (∑ i, w i * H (r i)) - d*q := by
    calc
      _ = ∑ i, ((7-q)^2 * H q - d*q)*w i := by
        rw [← Finset.mul_sum, hn, mul_one]
      _ ≤ ∑ i, ((7-q)^2 * (w i * H (r i)) - d*(w i*r i)) := by
        apply Finset.sum_le_sum
        intro i _
        dsimp [d]
        nlinarith [mul_nonneg (hw i) (tangent (r i) q (hr i) hq)]
      _ = _ := by rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hm]
  have hp : 0 < 7-q := by linarith
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hp)
  linarith only [b]

theorem future (g h : ℝ) (sym : g = h) (ret : h = 0) : g = 0 := sym.trans ret

theorem noise (w ω n : ℝ) (hw : 0 ≤ w) (hω : 0 < ω) (hn : 0 ≤ n) :
    w/(2*ω) ≤ w*(2*n+1)/(2*ω) := by
  apply div_le_div_of_nonneg_right _ (by positivity)
  nlinarith [mul_nonneg hw hn]

theorem echo (x y u v : ℝ) (h : x*y = u*v) :
    (x+y)^2-(x-y)^2 = (u+v)^2-(u-v)^2 := by
  linear_combination 4*h

theorem uvGate (x y : ℝ) (hx : x ≤ 925/1000) (hy : 1 ≤ y) :
    75/1000 ≤ y-x := by linarith

theorem orderLimits (p t : ℝ) (hp : 0 < p) (ht : 0 < t) :
    (p^2+t^2) * (1/(p^2+t^2)) = 1 ∧
    1 - p^2/(p^2+t^2) = t^2/(p^2+t^2) := by
  have h : 0 < p^2+t^2 := by positivity
  constructor <;> field_simp

theorem globalEntry (x y u v R t : ℝ) :
    (x+t*u)*R*(y+t*v)-x*R*y =
    t*(u*R*y+x*R*v)+t^2*(u*R*v) := by ring

theorem branchEntry (x y u R t : ℝ) :
    (x+t*u)*R*y-x*R*y = t*(u*R*y) := by ring

theorem pastOnly {n : ℕ} (R x y : Fin n → ℝ) (i : Fin n)
    (cut : ∀ j, i < j → R j = 0) (agree : ∀ j, j ≤ i → x j = y j) :
    ∑ j, R j*x j = ∑ j, R j*y j := by
  apply Finset.sum_congr rfl
  intro j _
  by_cases h : j ≤ i
  · rw [agree j h]
  · rw [cut j (lt_of_not_ge h), zero_mul, zero_mul]

theorem bell (u v a b : ℝ) :
    (u*a)*(v*b) = (v*a)*(u*b) := by ring

theorem casimir (b c : ℝ) :
    (b*(2*b+c+6)+c*(2*c+b+6))/6 = (b^2+b*c+c^2+3*b+3*c)/3 := by ring

theorem sextet : (10/3 : ℝ)/(4/3) = 5/2 := by norm_num

theorem kick (x y : ℝ) (hx : 0 < x) (hy : x ≤ y) :
    (y-x)/(x*y) = 1/x-1/y := by
  have h : 0 < y := by linarith
  field_simp

theorem poissonPilot (k : ℝ) (hk : 0 < k) :
    1-k/2 ≠ 1 := by linarith

end L347
#print axioms L347.secant
#print axioms L347.poleStep
#print axioms L347.spinGap
#print axioms L347.robust
#print axioms L347.improved
#print axioms L347.polyDivide
#print axioms L347.ratioNext
#print axioms L347.tangent
#print axioms L347.chord
#print axioms L347.mixture
#print axioms L347.future
#print axioms L347.noise
#print axioms L347.echo
#print axioms L347.uvGate
#print axioms L347.orderLimits
#print axioms L347.globalEntry
#print axioms L347.branchEntry
#print axioms L347.pastOnly
#print axioms L347.bell
#print axioms L347.casimir
#print axioms L347.sextet
#print axioms L347.kick
#print axioms L347.poissonPilot
