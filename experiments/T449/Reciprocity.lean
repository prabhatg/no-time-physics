/-
A layer g records a propagator. Transpose reverses a product, and conjugating
the mixing phase on each layer gives its transposed propagator.
-/
namespace LayerConjugation
def forward {M : Type} (one : M) (mul : M → M → M) : List M → M
  | [] => one
  | h :: t => mul (forward one mul t) h

def backwardConjugate {M : Type} (one : M) (mul : M → M → M)
    (conjugate : M → M) : List M → M
  | [] => one
  | h :: t => mul (conjugate h) (backwardConjugate one mul conjugate t)

theorem transpose_transport {M : Type} (one : M) (mul : M → M → M)
    (tr conjugate : M → M) (unitRule : tr one = one)
    (reverseProduct : ∀ a b, tr (mul a b) = mul (tr b) (tr a))
    (layers : List M) (medium : ∀ g ∈ layers, tr g = conjugate g) :
    tr (forward one mul layers) = backwardConjugate one mul conjugate layers := by
  induction layers with
  | nil => exact unitRule
  | cons h t ih =>
    have head := medium h (by simp)
    have tail : ∀ g ∈ t, tr g = conjugate g := by
      intro g hg
      exact medium g (by simp [hg])
    simp only [forward, backwardConjugate, reverseProduct, head, ih tail]
#print axioms transpose_transport
end LayerConjugation
