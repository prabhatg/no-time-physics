import Mathlib
namespace L487

-- A word of attempted events. true is A. false is B.
-- A closed word acts by the central sign raised to inversion parity.
def numA : List Bool → ℕ
 | [] => 0
 | true :: xs => numA xs + 1
 | false :: xs => numA xs
def numB : List Bool → ℕ
 | [] => 0
 | true :: xs => numB xs
 | false :: xs => numB xs + 1
def inversions : List Bool → ℕ
 | [] => 0
 | true :: xs => inversions xs
 | false :: xs => inversions xs + numA xs
def op {M : Type} [Monoid M] (A B : M) : List Bool → M
 | [] => 1
 | true :: xs => A * op A B xs
 | false :: xs => B * op A B xs

section
variable {M : Type} [Monoid M] (A B s : M)

theorem move (h : B*A = s*(A*B)) (ha : A*s = s*A) (n : ℕ) :
    B*A^n = s^n * (A^n * B) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ', pow_succ' s, ← mul_assoc, h, mul_assoc, mul_assoc A, ih]
    have c : A * s^n = s^n * A := (show Commute A s from ha).pow_right n
    simp only [mul_assoc]
    rw [← mul_assoc A, c]
    simp only [mul_assoc]

theorem order (h : B*A = s*(A*B)) (ha : A*s = s*A) (hb : B*s = s*B)
    (xs : List Bool) :
    op A B xs = s^(inversions xs) * (A^(numA xs) * B^(numB xs)) := by
  induction xs with
  | nil => simp [op, inversions, numA, numB]
  | cons b xs ih =>
    cases b
    · have c : B * s^(inversions xs) = s^(inversions xs) * B :=
        (show Commute B s from hb).pow_right _
      simp only [op, inversions, numA, numB, ih, pow_add, pow_one]
      rw [← mul_assoc, c, mul_assoc, ← mul_assoc B, move A B s h ha]
      simp only [mul_assoc, (show Commute B (B ^ numB xs) from
        (Commute.refl B).pow_right _).eq]
    · have c : A * s^(inversions xs) = s^(inversions xs) * A :=
        (show Commute A s from ha).pow_right _
      simp only [op, inversions, numA, numB, ih, pow_succ']
      rw [← mul_assoc, c]
      simp only [mul_assoc]

theorem closedWord (h : B*A = s*(A*B)) (ha : A*s = s*A) (hb : B*s = s*B)
    (aa : A^2=1) (bb : B^2=1) (xs : List Bool) (m n : ℕ)
    (u : numA xs = 2*m) (v : numB xs = 2*n) :
    op A B xs = s^(inversions xs) := by
  rw [order A B s h ha hb, u, v, pow_mul, pow_mul B, aa, bb]
  simp
end

theorem defect (a b u v : ℝ) :
    ((a-u)^2+v^2)*((b-u)^2+v^2) =
    ((a-u)*(b-u)+v^2)^2+v^2*(a-b)^2 := by ring

theorem opposite (a b u v : ℂ) (h : (a-u)*(b-u) = v^2) :
    (a-u-v)*(b-u+v) + (b-u-v)*(a-u+v) = 0 := by
  linear_combination 2*h

theorem wide (x : ℝ) :
  (x*(x^2-4)*(x^2-2) + 4*x*(x^2-2))^2 = x^6*(x^2-2)^2 := by ring

theorem uniformBound (x : ℝ) (hx : |x| ≤ 1/2) :
    let d := x^6*(x^2-2)^2
    d/(64+d) ≤ 1/1024 := by
  have a : x^2 ≤ 1/4 := by
    obtain ⟨l,r⟩ := abs_le.mp hx
    nlinarith
  have b : x^6 ≤ 1/64 := by
    have t := pow_le_pow_left₀ (sq_nonneg x) a 3
    norm_num [← pow_mul] at t
    exact t
  have c : (x^2-2)^2 ≤ 4 := by nlinarith [sq_nonneg x]
  have e := mul_le_mul b c (sq_nonneg _) (by norm_num)
  dsimp
  apply (div_le_iff₀ (by positivity : 0 < 64 + x^6*(x^2-2)^2)).2
  linarith

theorem matchLead (x : ℝ) (h : x ≠ 0) (k : x^2-2 ≠ 0) :
  (x*(x^2-4)/(x^2-2)-x/2)*((x^2-2)/x-x/2) =
    (x^2-6)*(x^2-4)/(4*(x^2-2)) := by
  field_simp
  ring

theorem filterIdentity (r t : ℂ) : ((r+t)/2) + ((r-t)/2) = r := by ring

theorem darkMarker (p q m : ℝ) (h : m = 0) :
    ((1+m)*p+(1-m)*q)/2 = (p+q)/2 := by rw [h]; ring

theorem visibility (s v : ℝ) (h : 2*s=1+v) (k : 1000*s=976) :
    1000*v=952 := by linarith

theorem failRank (a b c d : ℝ) (h : a*d = b*c)
    (hab : a = b) (hcd : c = -d) : a = 0 ∨ d = 0 := by
  apply mul_eq_zero.mp
  rw [← hab, hcd] at h
  linarith

theorem energyRescale (J t a : ℝ) (ha : a ≠ 0) : (a*J)*(t/a) = J*t := by
  field_simp
  ring

theorem oddWord {M : Type} [Monoid M] (A B s : M)
    (h : B*A = s*(A*B)) (ha : A*s = s*A) (hb : B*s = s*B)
    (aa : A^2=1) (bb : B^2=1) (ss : s^2=1) (xs : List Bool) (m n k : ℕ)
    (u : numA xs = 2*m) (v : numB xs = 2*n) (i : inversions xs = 2*k+1) :
    op A B xs = s := by
  rw [closedWord A B s h ha hb aa bb xs m n u v, i, pow_succ, pow_mul, ss]
  simp

-- Every accepted amplitude has the same operator. Environment labels need not agree.
theorem recordFactor {ι : Type} [Fintype ι] (w u : ι → ℂ) (s : ℂ)
    (h : ∀ i, u i = s) : (∑ i, w i * u i) = (∑ i, w i) * s := by
  simp only [h, Finset.sum_mul]

theorem probeLeak (x y d p : ℝ) (ov : d^2+x^2+y^2 ≤ 1)
    (pass : 4*p = 3+x) : d^2 + (4*p-3)^2 ≤ 1 := by
  rw [pass]
  nlinarith [sq_nonneg y]

theorem workLower (r : ℝ) (h : 0 < r) : 20 ≤ (r+5/r)^2 := by
  have e : (r+5/r)^2 - 20 = (r-5/r)^2 := by
    field_simp
    ring
  linarith [sq_nonneg (r-5/r)]

theorem fairSteps (x : ℤ) :
    2*(16-x^2) = 2 + (16-(x-1)^2) + (16-(x+1)^2) := by ring

theorem tagOverlap (p q m : ℝ) (u : p ≤ 1) (v : q ≥ 0) (a : q ≤ 1)
    (b : -1 ≤ m) (c : m ≤ 1) (d : p ≥ 0) :
    0 ≤ ((1+m)*p+(1-m)*q)/2 ∧ ((1+m)*p+(1-m)*q)/2 ≤ 1 := by
  have k : 0 ≤ 1+m := by linarith
  have l : 0 ≤ 1-m := by linarith
  constructor
  · exact div_nonneg (add_nonneg (mul_nonneg k d) (mul_nonneg l v)) (by norm_num)
  · linarith [mul_le_mul_of_nonneg_left u k, mul_le_mul_of_nonneg_left a l]

end L487
#print axioms L487.move
#print axioms L487.order
#print axioms L487.closedWord
#print axioms L487.defect
#print axioms L487.opposite
#print axioms L487.wide
#print axioms L487.uniformBound
#print axioms L487.matchLead
#print axioms L487.filterIdentity
#print axioms L487.darkMarker
#print axioms L487.visibility
#print axioms L487.failRank
#print axioms L487.energyRescale
#print axioms L487.oddWord
#print axioms L487.recordFactor
#print axioms L487.probeLeak
#print axioms L487.workLower
#print axioms L487.fairSteps
#print axioms L487.tagOverlap
