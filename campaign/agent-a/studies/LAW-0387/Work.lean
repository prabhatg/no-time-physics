import Mathlib

noncomputable section
namespace L387

variable {ι : Type} [Fintype ι]

theorem retarded (w : ι → ℝ) (G : ι → ℝ → ℝ)
    (h : ∀ i t, t < 0 → G i t = 0) (t : ℝ) (ht : t < 0) :
    (∑ i, w i * G i t) = 0 := by
  exact Finset.sum_eq_zero fun i _ => by rw [h i t ht, mul_zero]

theorem stable (w g : ι → ℝ) (M : ℝ) (hw : ∀ i, 0 ≤ w i)
    (hn : ∑ i, w i = 1) (hb : ∀ i, g i ≤ M) :
    (∑ i, w i * g i) ≤ M := by
  calc
    _ ≤ ∑ i, w i * M := Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hb i) (hw i)
    _ = M := by rw [← Finset.sum_mul, hn, one_mul]

theorem mellin (w u r : ι → ℝ) (hu : ∀ i, 0 < u i)
    (hr : ∀ i, 0 ≤ r i) (hw : ∀ i, 0 ≤ w i) :
    0 ≤ ∑ i, w i * u i * r i :=
  Finset.sum_nonneg fun i _ => mul_nonneg (mul_nonneg (hw i) (hu i).le) (hr i)

theorem factor (w m : ι → ℝ) (R : ℝ) :
    (∑ i, w i * (m i * R)) = (∑ i, w i * m i) * R := by
  rw [Finset.sum_mul]
  simp only [mul_assoc]

theorem negativeMoment (R M : ℝ) (hr : R < 0) (hm : 0 < M) :
    ¬ 0 ≤ M * R := not_le.mpr (mul_neg_of_pos_of_neg hm hr)

theorem sumRule (w : ι → ℝ) (hn : ∑ i, w i = 1) :
    (∑ i, w i * (-1 : ℝ)) = -1 := by rw [← Finset.sum_mul, hn, one_mul]

theorem obstruction (r : ι → ℝ) (ht : ∑ i, r i = -1) :
    ¬ (∀ i, 0 ≤ r i) := by
  intro h
  have hp : 0 ≤ ∑ i, r i := Finset.sum_nonneg fun i _ => h i
  linarith

theorem testSquare (w f : ι → ℝ) (hw : ∀ i, 0 ≤ w i) :
    0 ≤ ∑ i, w i * (f i)^2 :=
  Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (sq_nonneg _)

theorem euclidean (x y s : ℝ) (hx : 0 < x) (hxy : x ≤ y) (hs : 0 ≤ s) :
    x/(x+s) ≤ y/(y+s) := by
  rw [div_le_div_iff₀ (by linarith : 0 < x+s) (by linarith : 0 < y+s)]
  nlinarith [mul_nonneg (sub_nonneg.mpr hxy) hs]

theorem mixedCut (a b k : ℝ) (ha : 0 < a) (hb : b < 0) (hk : 0 < k) :
    a*b*k < 0 := mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg ha hb) hk

theorem veto (plus minus : ℝ) (h : plus < -minus) : ¬ 0 ≤ plus+minus := by linarith

theorem rival (k d : ℝ) (hk : 0 < k) (hd : 0 < d) :
    1/k - 1/(k+d) = d/(k*(k+d)) := by
  have hp : 0 < k+d := by linarith
  field_simp

theorem shot (q n : ℝ) (hq : 0 < q) (hu : q < 1) (hn : 0 < n) :
    0 < (1-q)/(n*q) := div_pos (by linarith) (mul_pos hn hq)
#print axioms retarded
#print axioms stable
#print axioms mellin
#print axioms factor
#print axioms negativeMoment
#print axioms sumRule
#print axioms obstruction
#print axioms testSquare
#print axioms euclidean
#print axioms mixedCut
#print axioms veto
#print axioms rival
#print axioms shot

theorem finiteSpectralTest (w : ι → ℝ) :
    (∀ i, 0 ≤ w i) ↔ (∀ f : ι → ℝ, 0 ≤ ∑ i, w i * (f i)^2) := by
  classical
  constructor
  · exact fun hw f => testSquare w f hw
  · intro h j
    have hj := h (fun i => if i = j then 1 else 0)
    rw [Finset.sum_eq_single j] at hj
    · simpa using hj
    · intro i _ hij
      simp [hij]
    · simp

#print axioms finiteSpectralTest
end L387
