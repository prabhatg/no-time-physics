import Mathlib

namespace L346
open Real Finset
theorem triple (a b c : ℝ) :
    4*sin a*sin b*sin c = sin (a+b-c)+sin (a-b+c)+sin (-a+b+c)-sin (a+b+c) := by
  simp only [sin_add, sin_sub, cos_sub, cos_add, sin_neg, cos_neg]
  ring

-- Schur complement tested on any vector. v is its filtered image, k its
-- K image, u its least squares reconstruction. No commutation assumed.
theorem gram (S : Finset ℕ) (k u : ℕ → ℝ)
    (normal : ∑ i ∈ S, (k i-u i)*u i = 0) :
    (∑ i ∈ S, u i^2) ≤ ∑ i ∈ S, k i^2 := by
  have he : (∑ i ∈ S, k i^2) - (∑ i ∈ S, u i^2) =
      (∑ i ∈ S, (k i-u i)^2) + 2*(∑ i ∈ S, (k i-u i)*u i) := by
    rw [← sum_sub_distrib, mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intros
    ring
  rw [normal, mul_zero, add_zero] at he
  apply sub_nonneg.mp
  rw [he]
  exact sum_nonneg (fun i _ => sq_nonneg _)

theorem arrival (H r : ℝ) (h : 1+H*r ≠ 0) :
    HasDerivAt (fun x : ℝ => (x/(1+H*x))^2/2) (r/(1+H*r)^3) r := by
  have A : HasDerivAt (fun x : ℝ => x) 1 r := hasDerivAt_id' r
  have B := (hasDerivAt_const r (1:ℝ)).add (A.const_mul H)
  convert (((A.div B h).pow 2).div_const (2:ℝ)) using 1
  simp only [one_mul, mul_one, Nat.cast_ofNat, Nat.reduceSub, pow_one]
  field_simp
  ring

theorem W2 (s : ℝ) (hs : 12 ≤ s) :
    35-49*s+16*s^2-4*s^3/3 < 0 := by
  have p : 0 ≤ s^2 * (s-12) := mul_nonneg (sq_nonneg s) (by linarith)
  linarith

theorem strictLoss (s : ℝ) (j : s ≤ 1/10) :
    0 < 35-49*s+16*s^2-4*s^3/3 := by
  nlinarith [mul_nonneg (sq_nonneg s) (show 0 ≤ 12-s by linarith)]

theorem future (a b u v : ℝ) (hb : 0 < b)
    (h : b*45/100 ≤ u+v) : a-u-v < a := by linarith

theorem symmetricCausal {ι : Type} (R : ι → ι → Prop) (A : ι → ι → ℝ)
    (sym : ∀ i j, A i j = A j i) (ret : ∀ i j, ¬R j i → A i j = 0)
    (i j : ι) (lt : ¬R i j) : A i j = 0 := by
  rw [sym i j, ret j i lt]

theorem noSplit (a b c : ℝ) (h : a ≠ 0) (h1 : b=0) (h2 : c=0) :
    a ≠ b+c := by simp [h1,h2,h]

theorem noLocalRepair (a b c : ℝ) (h : a < b) : a+c < b+c :=
  by linarith

theorem noise (a t : ℝ) (h : 0 < t) (k : 1 ≤ a*t) : (1-t)/t ≤ a-1 := by
  rw [div_le_iff₀ h]; nlinarith

theorem induced (s f v : ℤ) :
    (s+f-4*v)-(s-2*f+2*v)=3*(f-2*v) := by ring
theorem impossible (s f v : ℤ) (h : s-2*f+2*v=0) (k : s+f-4*v=38) :
    False := by omega

theorem pole (x y : ℝ) (hx : x ≠ 0) (hy : 1+y*x ≠ 0) :
    1/(x*(1+y*x))=1/x-y/(1+y*x) := by field_simp;ring
theorem source (u v : ℝ) :
    (u-v/3)-v/6=u-v/2 := by ring
theorem static (t s : ℝ) :
    2*((2/3)*t-s/6)=(4/3)*t-s/3 := by ring
theorem casimir : (1:ℝ)+1-1/(2*(1+1+2))=15/8 := by norm_num
theorem bracket (g : ℝ) : 1-g^2/2+g^2/2=1 := by ring
end L346

#print axioms L346.triple
#print axioms L346.gram
#print axioms L346.arrival
#print axioms L346.W2
#print axioms L346.strictLoss
#print axioms L346.future
#print axioms L346.symmetricCausal
#print axioms L346.noSplit
#print axioms L346.noLocalRepair
#print axioms L346.noise
#print axioms L346.induced
#print axioms L346.impossible
#print axioms L346.pole
#print axioms L346.source
#print axioms L346.static
#print axioms L346.casimir
#print axioms L346.bracket
