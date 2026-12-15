import Std
namespace Order184
-- Inversion about the midpoint is the composition of an origin flip and a translation.
abbrev Point := Fin 4 → Int
def turn (a b x : Point) : Point := fun i => a i + b i - x i
theorem swapLeft (a b : Point) : turn a b a = b := by
  funext i
  unfold turn; omega
theorem swapRight (a b : Point) : turn a b b = a := by
  funext i
  simp [turn]
theorem trivialFuture (R : Point → Point → Prop)
    (antisymm : ∀ a b, R a b → R b a → a = b)
    (inv : ∀ a b x y, R x y → R (turn a b x) (turn a b y))
    (x y : Point) (h : R x y) : x = y := by
  have p := inv x y x y h
  rw [swapLeft,swapRight] at p
  exact antisymm x y h p

def pair (R : α → α → Prop) (x y : α) : Prop :=
  x ≠ y ∧ ∃ z, ∀ w, R w z ↔ (w = x ∨ w = y)
-- R here means atom incidence. The domain of w can contain nonatoms.
theorem mapEdge (R : α → α → Prop) (p q : α → α)
    (left : ∀ x, q (p x) = x) (right : ∀ x, p (q x) = x)
    (cov : ∀ x y, R (p x) (p y) ↔ R x y) (x y : α)
    (a : pair R x y) : pair R (p x) (p y) := by
  rcases a with ⟨ne,z,h⟩
  have inj : ∀ u v, p u = p v → u = v := by
    intro u v e
    rw [← left u, ← left v, e]
  refine ⟨fun e => ne (inj _ _ e), p z, ?_⟩
  intro w
  have k : R w (p z) ↔ R (q w) z := by
    have k := cov (q w) z
    rwa [right] at k
  rw [k,h]
  constructor
  · rintro (e | e)
    · exact Or.inl ((right w).symm.trans (congrArg p e))
    · exact Or.inr ((right w).symm.trans (congrArg p e))
  · rintro (rfl | rfl)
    · exact Or.inl (left _)
    · exact Or.inr (left _)

-- A positive common normalization cancels from each principal characteristic.
theorem characteristic (z t s : Int) (hz : z ≠ 0) :
    z * t = z * s ↔ t = s := by
  constructor
  · exact Int.eq_of_mul_eq_mul_left hz
  · intro h; rw [h]
-- A direction-dependent quartic correction cannot change a homogeneous quadratic by rescaling.
theorem separateOrders (q r : Int) (unit : q+r=0) (twice : 4*q+16*r=0) :
    q=0 ∧ r=0 := by omega
-- Three-member obstruction to a product causal cone symmetry.
theorem noTwoWayFix (f r s : Int) (h : 0 < s) (a : f = 4*s) (b : r = 12*s) :
    f ≠ r := by omega
#print axioms mapEdge
#print axioms trivialFuture
#print axioms characteristic
end Order184
