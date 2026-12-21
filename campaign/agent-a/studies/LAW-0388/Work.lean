import Mathlib

noncomputable section
namespace L388
variable {ι : Type} [Fintype ι]

def response (w s : ι → ℝ) (x : ℝ) : ℝ :=
  1 + ∑ i, w i * (x / (x + s i))

theorem euclidean (x y s : ℝ) (hx : 0 < x) (hxy : x ≤ y) (hs : 0 ≤ s) :
    x/(x+s) ≤ y/(y+s) := by
  rw [div_le_div_iff₀ (by linarith : 0 < x+s) (by linarith : 0 < y+s)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hxy) hs]

theorem spectralMono (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hs : ∀ i, 0 ≤ s i) (x y : ℝ) (hx : 0 < x) (hxy : x ≤ y) :
    response w s x ≤ response w s y := by
  unfold response
  apply add_le_add (le_refl _)
  exact (Finset.sum_le_sum fun i _ =>
    mul_le_mul_of_nonneg_left (euclidean x y (s i) hx hxy (hs i)) (hw i))

theorem spectralFloor (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hs : ∀ i, 0 ≤ s i) (x : ℝ) (hx : 0 < x) :
    1 ≤ response w s x := by
  have h : 0 ≤ ∑ i, w i * (x / (x + s i)) := Finset.sum_nonneg fun i _ =>
    mul_nonneg (hw i) (div_nonneg hx.le (add_nonneg hx.le (hs i)))
  unfold response
  linarith

theorem thinStep (p s r : ℝ) (hp : 0 < p) (hr : 0 < r) :
    (1-p)+p*(1-s/(p*r)) = 1-s/r := by
  field_simp
  ring

theorem thinInterval (p s r : ℝ) (hp : 0 < p) (hr : 0 < r) (n : ℕ) :
    ((1-p)+p*(1-s/(p*r)))^n = (1-s/r)^n := by
  rw [thinStep p s r hp hr]

theorem triple (p h lineRate a : ℝ) (hp : 0 < p) (hh : 0 < h) (hl : 0 < lineRate) :
    p^2 * ((p*a)/(lineRate*(p*h)^3)) = a/(lineRate*h^3) := by
  field_simp
  ring

theorem markedDeletion (p h lineRate : ℝ) (a : ι → ℝ)
    (hp : 0 < p) (hh : 0 < h) (hl : 0 < lineRate) :
    (∑ i, p^2 * ((p*a i)/(lineRate*(p*h)^3))) = ∑ i, a i/(lineRate*h^3) := by
  exact Finset.sum_congr rfl fun i _ => triple p h lineRate (a i) hp hh hl

theorem coneSign (d a : ℝ) (hd : d < 0) (ha : 0 ≤ a) :
    d/(1+a) < 0 := div_neg_of_neg_of_pos hd (by linarith)

theorem improvement (w b q : ℝ) (hw : w ≤ 0) (hb : 0 ≤ b) (hq : 0 ≤ q) :
    0 ≤ q - 2*w*b := by nlinarith [mul_nonpos_of_nonpos_of_nonneg hw hb]

#print axioms euclidean
#print axioms spectralMono
#print axioms spectralFloor
#print axioms thinStep
#print axioms thinInterval
#print axioms triple
#print axioms markedDeletion
#print axioms coneSign
#print axioms improvement
end L388
