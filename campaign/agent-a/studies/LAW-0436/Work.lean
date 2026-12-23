import Mathlib
namespace L436

def callHigh (k x : ℕ) : Bool := decide (k ≤ x)
theorem cut424 (x : ℕ) : callHigh 6 x = true ↔ 6 ≤ x := by simp [callHigh]
theorem cut427 (x : ℕ) : callHigh 3 x = true ↔ 3 ≤ x := by simp [callHigh]
theorem cut429 (x : ℕ) : callHigh 5 x = true ↔ 5 ≤ x := by simp [callHigh]
theorem cut430 (x : ℕ) : callHigh 35 x = true ↔ 35 ≤ x := by simp [callHigh]
theorem cut432 (x : ℕ) : callHigh 35 x = true ↔ 35 ≤ x := by simp [callHigh]
theorem cut433 (x : ℕ) : callHigh 456 x = true ↔ 456 ≤ x := by simp [callHigh]
theorem cut434 (x : ℕ) : callHigh 5 x = true ↔ 5 ≤ x := by simp [callHigh]
theorem cut435 (x : ℕ) : callHigh 6642 x = true ↔ 6642 ≤ x := by simp [callHigh]

theorem strictSum (x : ℤ) : 22115 < 49*x ↔ 452 ≤ x := by omega

noncomputable def energy (A B d : ℝ) := A*d*(d-1)/2 - B*d
theorem empty (A B : ℝ) (h : 0 < B) : energy A B 1 < energy A B 0 := by
  unfold energy
  linarith
theorem excess (A B d : ℝ) (h : 0 < B) (h' : B < A) (hd : 2 ≤ d) :
    energy A B 1 < energy A B d := by
  have hp : 0 < A := by linarith
  have hm : 0 < A*d/2-B := by nlinarith
  have hk : 0 < d-1 := by linarith
  unfold energy
  nlinarith [mul_pos hk hm]

theorem completeOrEmpty {X Y : Type*} [Nonempty X] [Nonempty Y]
    (f : X → Y → Prop) (h : ∀ i j k l, f i j ↔ f k l) :
    (∀ i j, f i j) ∨ (∀ i j, ¬ f i j) := by
  by_cases u : ∃ i j, f i j
  · obtain ⟨i,j,v⟩ := u
    exact Or.inl (fun k l => (h i j k l).mp v)
  · exact Or.inr (fun i j v => u ⟨i,j,v⟩)

theorem shortcut (p : ℝ) (h : 0 < p) : (1:ℝ)/2 < (1+p)/2 := by linarith
theorem secondMoment (N : ℝ) (h : 1 < N) :
    1/N + (1-1/N)*(-1/(N-1))^2 = 1/(N-1) := by
  have a : N ≠ 0 := by linarith
  have b : N-1 ≠ 0 := by linarith
  field_simp
  <;> ring

theorem reflection : ((2:ℚ)/7)^2/2 = 2/49 := by norm_num
end L436
#print axioms L436.cut424
#print axioms L436.cut427
#print axioms L436.cut429
#print axioms L436.cut430
#print axioms L436.cut432
#print axioms L436.cut433
#print axioms L436.cut434
#print axioms L436.cut435
#print axioms L436.strictSum
#print axioms L436.empty
#print axioms L436.excess
#print axioms L436.completeOrEmpty
#print axioms L436.shortcut
#print axioms L436.secondMoment
#print axioms L436.reflection
