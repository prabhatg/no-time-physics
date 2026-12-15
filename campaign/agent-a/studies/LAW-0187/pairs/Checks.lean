import Std
namespace PairStudy
set_option maxHeartbeats 6000000

-- Opposite windings, free temporal phase projection.
theorem cancel (n m θ : Int) (e : n = m) : n * θ + m * (-θ) = 0 := by
  subst n
  rw [Int.mul_neg]; omega

-- A compact finite sum retains differences that are multiples of J.
theorem alias (n m J : Int) (hJ : 0 < J) (h : -J < n-m ∧ n-m < J)
    (k : Int) (hk : n-m = k*J) : n = m := by
  by_cases hp : 0 < k
  · have h' := Int.mul_le_mul_of_nonneg_right (show 1 ≤ k by omega) (show 0 ≤ J by omega)
    simp at h'
    omega
  by_cases hn : k < 0
  · have h' := Int.mul_le_mul_of_nonneg_right (show k ≤ -1 by omega) (show 0 ≤ J by omega)
    simp at h'
    omega
  have : k = 0 := by omega
  simp [this] at hk
  omega

-- Weighted lower bound for arbitrary finite spectral mixtures after clearing
-- common positive denominators. Summands are (weight, cosh energy).
def numer : List (Nat × Nat) → Nat
  | [] => 0
  | (w,x) :: xs => w*x + numer xs
def denom : List (Nat × Nat) → Nat
  | [] => 0
  | (w,_) :: xs => w + denom xs

theorem threshold (L : Nat) (xs : List (Nat × Nat))
    (hw : ∀ u ∈ xs, L ≤ u.2) : denom xs * L ≤ numer xs := by
  induction xs with
  | nil => simp [numer, denom]
  | cons u xs ih =>
    rcases u with ⟨w,x⟩
    have h1 : L ≤ x := hw (w,x) (by simp)
    have h2 := ih (fun v hv => hw v (by simp [hv]))
    simp only [numer, denom, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left w h1) h2

-- Total momentum and opposite spatial twists in doubled integer units.
theorem shares (p k θ : Int) : (2*k+θ)+(2*(p-k)-θ)=2*p := by omega

-- A compact pair cancels residual global phase, a time-separated single does not.
theorem neutral (x y g : Int) : -(x+g) + (y+g) = y-x := by omega

-- Two independent single-line energy offsets shift an apparent binding equally.
theorem apparent (e f E a b : Int) :
    ((e+a)+(f+b)-E) - (e+f-E) = a+b := by omega

#print axioms alias
#print axioms threshold
#print axioms apparent
end PairStudy
