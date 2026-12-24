import Mathlib

namespace L475
noncomputable section
def diff : ℕ → (ℝ → ℝ) → ℝ → ℝ
  | 0, f, x => f x
  | n+1, f, x => diff n f x - diff n f (x+1)

def col (n z u v l : ℝ) :=
  ((n-z-l)*(1-z-l) + 3*(z+l-1)*(z*u-l*v))/4

theorem single (n z : ℝ) : diff 1 (col n z (1/3) 1) 0 = n/4 := by
  simp [diff, col] <;> ring
theorem pair (n z u : ℝ) : diff 2 (col n z u (1/3)) 0 = 0 := by
  simp [diff, col] <;> ring
theorem higher (s : ℕ) (n z u v x : ℝ) :
    diff (s+3) (col n z u v) x = 0 := by
  induction s generalizing x with
  | zero => simp [diff, col] <;> ring
  | succ s ih =>
    change diff (s+3) _ x - diff (s+3) _ (x+1) = 0
    rw [ih, ih, sub_self]

theorem constantColumn (n z : ℝ) :
    ((n-z)*(1-z)+3*z*(z-1))/4 = n*(1-z)/4+z*(z-1) := by ring

theorem idleRatio (n z : ℝ) (h : 0 ≤ z) (k : z ≤ n-1) :
    -(n-2)/4 ≤ (1-z)/4 ∧ (1-z)/4 ≤ 3/8 := by constructor <;> linarith
theorem rootRatio (n z : ℝ) (h : 2 ≤ z) (k : z ≤ n) :
    0 ≤ 3*(z-1) ∧ 3*(z-1) ≤ 3*(n-1) := by constructor <;> linarith

theorem sandwich {ι : Type} (s : Finset ι) (x w : ι → ℝ) (a b : ℝ)
    (hx : ∀ i ∈ s, 0 ≤ x i) (hw : ∀ i ∈ s, a ≤ w i ∧ w i ≤ b) :
    a * (∑ i ∈ s, x i) ≤ ∑ i ∈ s, w i * x i ∧
    (∑ i ∈ s, w i * x i) ≤ b * ∑ i ∈ s, x i := by
  simp only [Finset.mul_sum]
  constructor
  · exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi).1 (hx i hi)
  · exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi).2 (hx i hi)

theorem stability (n d e S T : ℝ) (h : 2 ≤ n)
    (hs : S=3*n*(2*n-1)*e/2) (ht : T=n*(n-1)*d+3*n^2*e/8)
    (lo : -(n-2)/4*S ≤ T) (hi : T ≤ 3/8*S) :
    -3*(n-1)*e/4 ≤ d ∧ 16*(n-1)*d ≤ 3*(4*n-3)*e := by
  rw [hs, ht] at lo hi
  have hn : 0 < n := by linarith
  constructor
  · apply le_of_mul_le_mul_left _ (mul_pos hn (show 0 < n-1 by linarith))
    linarith
  · apply le_of_mul_le_mul_left _ hn
    linarith

theorem rigid (n d : ℝ) (h : 2 ≤ n) (lo : 0 ≤ d) (hi : 16*(n-1)*d ≤ 0) :
    d=0 := by
  have hp : 0 < 16*(n-1) := by linarith
  exact le_antisymm (le_of_mul_le_mul_left (by simpa using hi) hp) lo

theorem propagate (f : ℕ → ℝ) (h : ∀ k, f (k+1) - f k = 0) (m : ℕ) :
    f m = f 0 := by
  induction m with
  | zero => rfl
  | succ m ih => exact (sub_eq_zero.mp (h m)).trans ih

theorem oneZero (c x y z : ℝ) (a : c+x=0) (b : c+y=0) (d : c+z=0)
    (h : 0 ≤ c+x+y+z) : c+x+y+z = -2*c ∧ 0 ≤ -2*c := by
  constructor <;> linarith

theorem terminal (w : ℕ → ℝ) (r : ℝ) (h : w 0=0)
    (step : ∀ i, w (i+1)-w i=r/2) (m : ℕ) : w m = m*r/2 := by
  induction m with
  | zero => simp [h]
  | succ m ih =>
    push_cast
    linarith [step m]

theorem tagRule (n e p w j : ℝ)
    (h : 3*(2*n-1)*(p-2/3)=2*(1-2*e))
    (hw : w=3*n*(p-2/3)) (hj : j=4*n*e-n) :
    j=n-(2*n-1)*w := by
  rw [hw,hj]
  linear_combination n*h

theorem battery (n k : ℤ) : 4*n-4*k+(4*k-n)=3*n := by ring
theorem variance (n q : ℝ) :
    16*(3*n/16+n*(n-1)*(q-1/16))=3*n+n*(n-1)*(16*q-1) := by ring
end
end L475
#print axioms L475.single
#print axioms L475.pair
#print axioms L475.higher
#print axioms L475.constantColumn
#print axioms L475.idleRatio
#print axioms L475.rootRatio
#print axioms L475.sandwich
#print axioms L475.stability
#print axioms L475.rigid
#print axioms L475.propagate
#print axioms L475.oneZero
#print axioms L475.terminal
#print axioms L475.tagRule
#print axioms L475.battery
#print axioms L475.variance
