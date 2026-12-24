import Mathlib

namespace L473
-- A correct record points to the next site after the sole 1.
theorem firstSite (p a b c : ℝ) (ha : a ≤ p) (hb : b ≤ 1-p) (hc : c ≤ 1) :
    (a+b+c)/3 ≤ 2/3 := by linarith

-- The first flag is fixed. If absent, the second choice of flag uses only
-- the first input. On each first-bit slice at most two mixed words win.
theorem branches (a b : ℕ) (ha : a ≤ 2) (hb : b ≤ 2) : a+b ≤ 4 := by omega

theorem weighted {ι : Type} (s : Finset ι) (w x : ι → ℝ) (b : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hs : ∑ i ∈ s, w i = 1)
    (hx : ∀ i ∈ s, x i ≤ b) : ∑ i ∈ s, w i * x i ≤ b := by
  calc
    _ ≤ ∑ i ∈ s, w i * b := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (hx i hi) (hw i hi)
    _ = b := by rw [← Finset.sum_mul, hs, one_mul]

theorem certificate {ι : Type} (s : Finset ι) (w x : ι → ℝ) (b p d : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i) (hd : 0 < d)
    (he : ∑ i ∈ s, w i*x i = d*(b-p)) : p ≤ b := by
  have h : 0 ≤ d*(b-p) := by
    rw [← he]
    exact Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (hx i hi)
  by_contra! hbad
  exact (not_lt_of_ge h) (mul_neg_of_pos_of_neg hd (sub_neg.mpr hbad))

noncomputable def share (n : ℝ) := (n-1)/(2*n-1)
noncomputable def rate (n : ℝ) := (4*n-1)/(3*(2*n-1))

theorem shares (n : ℝ) (h : 1 ≤ n) :
    0 ≤ share n ∧ share n < 1 := by
  unfold share
  have hd : 0 < 2*n-1 := by linarith
  constructor
  · exact div_nonneg (by linarith) hd.le
  · exact (div_lt_one hd).mpr (by linarith)

theorem matchEmpty (n : ℝ) (h : 1 ≤ n) :
    share n * (1/2) + (1-share n) * (1/(4*n)) = 1/4 := by
  have hn : 0 < n := by linarith
  have hd : 0 < 2*n-1 := by linarith
  unfold share
  field_simp <;> ring

theorem mixture (n : ℝ) (h : 1 ≤ n) :
    share n * (2/3) + (1-share n) * (1/n+(1-1/n)*(2/3)) = rate n := by
  have hn : 0 < n := by linarith
  have hd : 0 < 2*n-1 := by linarith
  unfold share rate
  field_simp <;> ring

theorem excess (n : ℝ) (h : 1 ≤ n) :
    rate n - 2/3 = 1/(3*(2*n-1)) := by
  have hd : 0 < 2*n-1 := by linarith
  unfold rate
  field_simp <;> ring

theorem strict (n : ℝ) (h : 1 ≤ n) : 2/3 < rate n := by
  apply sub_pos.mp
  rw [excess n h]
  have hd : 0 < 2*n-1 := by linarith
  positivity

theorem decreases (n m : ℝ) (h : 1 ≤ n) (k : n < m) : rate m < rate n := by
  have hm : 1 ≤ m := by linarith
  have hpos : 0 < 3*(2*n-1) := by linarith
  have g := one_div_lt_one_div_of_lt hpos (show 3*(2*n-1) < 3*(2*m-1) by linarith)
  rw [← excess m hm, ← excess n h] at g
  linarith

theorem sizeForGap (n e : ℝ) (h : 1 ≤ n) (he : 0 < e) (k : 1+3*e < 6*n*e) :
    rate n - 2/3 < e := by
  rw [excess n h]
  apply (div_lt_iff₀ (by linarith : 0 < 3*(2*n-1))).mpr
  nlinarith

theorem three : rate 3 = 11/15 := by norm_num [rate]
theorem eight : rate 8 = 31/45 := by norm_num [rate]
theorem coupling (p q : ℝ) (h : p+q=1/2) :
    p=1/4+(p-q)/2 := by linarith

-- The Bernoulli bias map for the first saturation example.
noncomputable def flag (y z : ℝ) := 1/4+(y-z)/6-y*z/12
theorem fold (t : ℝ) : flag t t=flag (-t) (-t) := by unfold flag; ring
theorem shift (t : ℝ) : flag 0 0-flag t t=t^2/12 := by unfold flag; ring
theorem differential (x y z : ℝ) :
    (y-z)/6+(z-x)/6+(x-y)/6=0 := by ring
theorem interaction (x y z : ℝ) : (x*y)*(y*z)*(z*x)=(x*y*z)^2 := by ring

theorem fisherBlock (s q : ℝ) (h : 0 < q) (hs : 0 < s) (t : ℝ) :
    0 < q*(s+t^2) := by positivity
theorem dimension (d q : ℕ) (hd : 0 < d) (hq : 1 ≤ q) :
    d*(q-1) < d*((q+1)-1) := Nat.mul_lt_mul_of_pos_left (by omega) hd
end L473
#print axioms L473.firstSite
#print axioms L473.branches
#print axioms L473.weighted
#print axioms L473.certificate
#print axioms L473.shares
#print axioms L473.matchEmpty
#print axioms L473.mixture
#print axioms L473.excess
#print axioms L473.strict
#print axioms L473.decreases
#print axioms L473.sizeForGap
#print axioms L473.three
#print axioms L473.eight
#print axioms L473.coupling
#print axioms L473.fold
#print axioms L473.shift
#print axioms L473.differential
#print axioms L473.interaction
#print axioms L473.fisherBlock
#print axioms L473.dimension
