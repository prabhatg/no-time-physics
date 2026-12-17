import Std

namespace Threshold196

-- At a retained switch, changing (s,s) to (s²/scale,scale)
-- preserves the opposite-pair product and spends at most one scale
-- unit of total modulus variation. Both estimates clear denominators.
theorem switchCost (s scale : Int) (lo : 0≤s) (hi : s≤scale) :
    0 ≤ s*scale - s*s ∧
    s*scale-s*s + (scale-s)*scale ≤ scale*scale ∧
    s*s * (scale*scale) = (s*scale)*(s*scale) := by
  have hh := Int.mul_le_mul_of_nonneg_left hi lo
  have hz := Int.mul_nonneg lo lo
  rw [Int.sub_mul, ← Int.mul_assoc (s*scale), Int.mul_right_comm s scale s,
    Int.mul_assoc (s*s)]
  omega

-- For a simple cylinder each longitudinal edge belongs to exactly two
-- adjacent side faces. Haar projection at a seam forces equal signs.
theorem seam (sign : Nat → Int) (incident : ∀ j, sign (j+1)-sign j=0)
    (n : Nat) : sign n=sign 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h := incident n
    omega

-- Telescoping the missing work on a dyadic ladder. Lengths are in units
-- of the first shell. On any rational grid clear one common denominator.
theorem shell (v : Nat → Int) (bound : Int)
    (step : ∀ i, (2:Int)^i*(v (i+1)-v i) ≤ bound) (n : Nat) :
    (2:Int)^n*(v n-v 0) ≤ 2*bound*((2:Int)^n-1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have a := step n
    rw [Int.mul_sub] at ih a
    rw [Int.pow_succ,Int.mul_comm ((2:Int)^n) 2,Int.mul_sub,
      Int.mul_assoc 2 (2^n) (v (n+1)), Int.mul_assoc 2 (2^n) (v 0),
      Int.mul_sub (2*bound), Int.mul_left_comm (2*bound) 2, Int.mul_one]
    rw [Int.mul_sub] at ih
    omega

-- Reversing time on the lower half of the matched walk sum gives the
-- same endpoint sum. The transfer Cauchy inequality supplies the step.
theorem blocks (h : Nat → Nat) (den : Nat)
    (cs : ∀ m, h m*h m ≤ den*h (2*m)) (k : Nat) :
    h 1 ^ (2^k) * den ≤ den^(2^k) * h (2^k) := by
  induction k with
  | zero => simp [Nat.mul_comm]
  | succ k ih =>
    by_cases z : den=0
    · simp [z]
    apply Nat.le_of_mul_le_mul_right _ (Nat.pos_of_ne_zero z)
    rw [Nat.pow_succ 2 k,
      Nat.pow_mul, Nat.pow_mul]
    have a := Nat.pow_le_pow_left ih 2
    rw [Nat.mul_pow,Nat.mul_pow] at a
    have b := Nat.mul_le_mul_left ((den^(2^k))^2) (cs (2^k))
    rw [← Nat.pow_two] at b
    rw [Nat.mul_assoc,← Nat.pow_two,Nat.mul_assoc,Nat.mul_comm (h _),
      Nat.mul_comm (2^k) 2]
    exact Nat.le_trans a b

-- For a bounded detector against a unit-normalized observable, C1>0
-- propagates to every later separation by transfer log convexity.
theorem oddPropagation (c : Nat → Nat)
    (first : 0 < c 1)
    (convex : ∀ n, c (n+1)*c (n+1) ≤ c n*c (n+2)) (m : Nat) :
    0 < c (m+1) := by
  induction m with
  | zero => exact first
  | succ m ih =>
    have h := Nat.lt_of_lt_of_le (Nat.mul_pos ih ih) (convex m)
    apply Nat.pos_of_ne_zero
    intro z
    have hz : c (m+2)=0 := z
    simp [hz] at h

-- On any common rational grid represent B^r C(r) by a common
-- denominator with positive numerator h. Scaling by B^r preserves
-- log convexity, and B C(1) >= 1 >= C(0) starts the induction.
theorem oddQuantitative (h : Nat → Nat)
    (first : 0 < h 1) (start : h 0 ≤ h 1)
    (convex : ∀ n, h (n+1)*h (n+1) ≤ h n*h (n+2)) (m : Nat) :
    h m ≤ h (m+1) ∧ h 1 ≤ h (m+1) := by
  induction m with
  | zero => exact ⟨start,Nat.le_refl _⟩
  | succ m ih =>
    have pos := Nat.lt_of_lt_of_le first ih.2
    have d := Nat.le_trans (convex m) (Nat.mul_le_mul_right (h (m+2)) ih.1)
    have a := Nat.le_of_mul_le_mul_left d pos
    exact ⟨a,Nat.le_trans ih.2 a⟩

#print axioms oddQuantitative
#print axioms oddPropagation
#print axioms switchCost
#print axioms seam
#print axioms shell
#print axioms blocks
end Threshold196
