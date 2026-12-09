/-
Post-score supplement to B149/T398.
The transpose of a stack of symmetric slab propagators equals the product in
the opposite order. The row/column normalization of a two-channel unitary
forces equality of its off-diagonal squared transition moduli.
No Mathlib, axioms about a particular matrix, physical data, or sorry.
-/
namespace T398

def forward {M : Type} (unit : M) (mul : M → M → M) : List M → M
  | [] => unit
  | h :: t => mul (forward unit mul t) h

def reverseOrder {M : Type} (unit : M) (mul : M → M → M) : List M → M
  | [] => unit
  | h :: t => mul h (reverseOrder unit mul t)

theorem transpose_stack {M : Type} (unit : M) (mul : M → M → M) (tr : M → M)
    (trUnit : tr unit = unit) (anti : ∀ a b, tr (mul a b) = mul (tr b) (tr a))
    (stack : List M) (symmetric : ∀ g ∈ stack, tr g = g) :
    tr (forward unit mul stack) = reverseOrder unit mul stack := by
  induction stack with
  | nil => exact trUnit
  | cons h t ih =>
    have head := symmetric h (by simp)
    have tail : ∀ g ∈ t, tr g = g := by
      intro g hg
      exact symmetric g (by simp [hg])
    simp only [forward, reverseOrder, anti, head, ih tail]

theorem equal_transition_moduli {R : Type} [Add R]
    (leftCancel : ∀ (a b c : R), a + b = a + c → b = c)
    (diagonal outward inward unit : R)
    (row1 : diagonal + outward = unit) (column1 : diagonal + inward = unit) :
    outward = inward :=
  leftCancel diagonal outward inward (row1.trans column1.symm)

#print axioms transpose_stack
#print axioms equal_transition_moduli
end T398
