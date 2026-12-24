import Mathlib

namespace L474
noncomputable section
-- Alternating sum over all 0/i assignments on a support.
def diff : ℕ → (ℝ → ℝ) → ℝ → ℝ
  | 0, f, x => f x
  | n+1, f, x => diff n f x - diff n f (x+1)

theorem annihilate (s : ℕ) (a b x : ℝ) :
    diff (s+2) (fun l => a + b*l) x = 0 := by
  induction s generalizing x with
  | zero => simp [diff]; ring
  | succ s ih =>
    change diff (s+2) _ x - diff (s+2) _ (x+1) = 0
    rw [ih, ih, sub_self]

def coeff (n z u v l : ℝ) := n-z-l + 2*(n-1)*(z*u-l*v)
theorem cancel (s : ℕ) (n z u v : ℝ) :
    diff (s+2) (coeff n z u v) 0 = 0 := by
  have h : coeff n z u v = fun l => (n-z+2*(n-1)*z*u) + (-1-2*(n-1)*v)*l := by
    funext l
    unfold coeff
    ring
  rw [h, annihilate]

theorem singleton (n z u : ℝ) : diff 1 (coeff n z u 1) 0 = 2*n-1 := by
  simp [diff, coeff]
  <;> ring

theorem rowMass (n z : ℝ) : n-z+2*(n-1)*z = n+(2*n-3)*z := by ring
theorem split (n z : ℝ) : 3*(n-z)+2*n*(z-1) = n+(2*n-3)*z := by ring
theorem branches (n z : ℝ) (h : 1 ≤ z) (k : z ≤ n) :
    0 ≤ 3*(n-z) ∧ 0 ≤ 2*n*(z-1) := by
  constructor
  · linarith
  · exact mul_nonneg (by linarith) (by linarith)

theorem marginal (n z : ℝ) : 2*(n-z)+2*n*(z-1) = 2*(n-1)*z := by ring
theorem paired (a b c : ℝ) :
    (a+b+c)/3 = a/3 + 2/3*((b+c)/2) := by ring

def center (n e : ℝ) := 2/3+2*(1-2*e)/(3*(2*n-1))
theorem dual {ι : Type} (s : Finset ι) (w x : ι → ℝ) (n e b : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i)
    (he : ∑ i ∈ s, w i*x i = n*(1+(2*n-3)*e+3*(2*n-1)*b)) (hn : 1 ≤ n) :
    0 ≤ 1+(2*n-3)*e+3*(2*n-1)*b := by
  have h : 0 ≤ n*(1+(2*n-3)*e+3*(2*n-1)*b) := by
    rw [← he]
    exact Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (hx i hi)
  exact nonneg_of_mul_nonneg_right h (by linarith : 0 < n)

theorem envelope (n e b p : ℝ) (hn : 1 ≤ n)
    (hp : p = 2*(1-e)/3-2*b) (h1 : 0 ≤ e+b) (h2 : 0 ≤ (1-e)/3+b)
    (h3 : 0 ≤ 1+(2*n-3)*e+3*(2*n-1)*b) :
    p ≤ min (2*(1+2*e)/3) (min (center n e) (4*(1-e)/3)) := by
  refine le_min (by linarith) (le_min ?_ (by linarith))
  unfold center
  rw [← sub_le_iff_le_add']
  apply (le_div_iff₀ (by linarith : 0 < 3*(2*n-1))).mpr
  rw [hp]
  linarith

theorem middleMix (n a : ℝ) (h : 1 ≤ n) :
    center n ((1-a)/2+a/(4*n)) = 2/3+a/(3*n) := by
  have h1 : 0 < 2*n-1 := by linarith
  have h2 : 0 < n := by linarith
  unfold center
  field_simp
  <;> ring

theorem middleRange (n e : ℝ) (h : 1 ≤ n) (a : 1 ≤ 4*n*e) (b : e ≤ 1/2) :
    0 ≤ 2*n*(1-2*e)/(2*n-1) ∧ 2*n*(1-2*e)/(2*n-1) ≤ 1 := by
  have hd : 0 < 2*n-1 := by linarith
  constructor
  · exact div_nonneg (mul_nonneg (by linarith) (by linarith)) hd.le
  · apply (div_le_iff₀ hd).mpr
    linarith

theorem leftMix (n e : ℝ) (h : 1 ≤ n) :
    2/3+(4*n*e)/(3*n) = 2*(1+2*e)/3 := by
  have hn : 0 < n := by linarith
  field_simp
  <;> ring
theorem rightMix (e : ℝ) : 2*(1-e)*(2/3) = 4*(1-e)/3 := by ring
theorem calibrated (n : ℝ) (h : 1 ≤ n) :
    center n (1/4) = 2/3+1/(3*(2*n-1)) := by
  unfold center
  norm_num

theorem finiteCorrection (n e : ℝ) (h : 1 ≤ n) :
    n*(center n e-2/3) - (1-2*e)/3 = (1-2*e)/(3*(2*n-1)) := by
  have hd : 0 < 2*n-1 := by linarith
  unfold center
  field_simp
  <;> ring

theorem lowCounter :
    (2*(1+2*(1/16))/3 : ℝ) > 2/3 + (2*(1+2*(1/16))/3-2/3)/4 := by norm_num

theorem ternary (a b c d e f : ℝ) (h : a+b+c ≤ 1) (k : d+e+f ≤ 1) :
    (a+b+c+d+e+f)/3 ≤ 2/3 := by linarith
theorem controlled (p q b : ℝ) (h : p ≤ b) (k : q ≤ b) :
    (p+q)/2 ≤ b := by linarith
theorem cold (x y z : ℝ) (h : x+y ≤ 1) (k : z ≤ 1) :
    (x+y+z)/3 ≤ 2/3 := by linarith

theorem vertexTransfer (n a p : ℝ) (hp : p=2/3+a/(3*n)) (hn : 1 ≤ n) :
    3*n*(p-2/3)=a := by
  have h : 0 < n := by linarith
  rw [hp]
  field_simp
  <;> ring
end
end L474
#print axioms L474.annihilate
#print axioms L474.cancel
#print axioms L474.singleton
#print axioms L474.rowMass
#print axioms L474.split
#print axioms L474.branches
#print axioms L474.marginal
#print axioms L474.paired
#print axioms L474.dual
#print axioms L474.envelope
#print axioms L474.middleMix
#print axioms L474.middleRange
#print axioms L474.leftMix
#print axioms L474.rightMix
#print axioms L474.calibrated
#print axioms L474.finiteCorrection
#print axioms L474.lowCounter
#print axioms L474.ternary
#print axioms L474.controlled
#print axioms L474.cold
#print axioms L474.vertexTransfer
