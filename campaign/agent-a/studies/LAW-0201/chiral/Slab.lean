import Std
namespace Slab

-- Opposite surfaces at every corner, signed mode counts.
theorem opposite (r n : Int) : n*r + n*(-r) = 0 := by
  rw [Int.mul_neg]
  omega

theorem periodic (a b c d : Int) :
  (a - 3*b + 3*c - d) + (-a + 3*b - 3*c + d)=0 := by omega

-- Commutation with the normal translations in both directions forces a scalar.
theorem scalar {α : Type} [Zero α] (n : Nat) (f : Nat → Nat → α)
    (first : ∀ j, 0<j → j<n → f 0 j = 0)
    (column : ∀ i, 0<i → i<n → f i 0 = 0)
    (step : ∀ i j, i+1<n → j+1<n → f (i+1) (j+1)=f i j)
    (i j : Nat) (a : i<n) (b : j<n) : f i j = if i=j then f 0 0 else 0 := by
  induction i generalizing j with
  | zero =>
    cases j with
    | zero => simp
    | succ k => simpa using first (k+1) (by omega) b
  | succ i ih =>
    cases j with
    | zero => simpa using column (i+1) (by omega) a
    | succ k =>
      rw [step i k a b]
      simpa using ih k (by omega) (by omega)

-- Pairwise sum-of-squares identity for integer samples.
theorem expansion (x y : Int) :
 (x+y)*(x+y) + (x-y)*(x-y) = 2*(x*x + y*y) := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub]
  omega

-- Surface-to-mirror charge contrast implies a large profile range.
theorem contrast (a b d e : Int) (p : a ≤ e) (q : e≤d)
  (r : 100*d ≤ b) : 99*b ≤ 100*(b-a) := by omega

#print axioms opposite
#print axioms periodic
#print axioms scalar
#print axioms expansion
#print axioms contrast
end Slab
