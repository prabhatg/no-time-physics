import Std
namespace B30
-- E and R may be elements of any commutative associative multiplicative system.
-- Weighted integer or real network interpretation requires the two supplied update laws.
variable {α : Type} [Mul α]
theorem commute_product (E R s b Enew Rnew : α)
    (assoc : ∀ x y z : α, (x*y)*z=x*(y*z))
    (comm : ∀ x y : α, x*y=y*x)
    (he : Enew=(E*s)*b) (hr : b*Rnew=s*R) :
    Enew*Rnew=(s*s)*(E*R) := by
  calc
    Enew*Rnew = ((E*s)*b)*Rnew := by rw [he]
    _ = (E*s)*(b*Rnew) := assoc _ _ _
    _ = (s*E)*(s*R) := by rw [hr, comm E s]
    _ = s*(E*(s*R)) := assoc _ _ _
    _ = s*((E*s)*R) := by rw [assoc E s R]
    _ = s*((s*E)*R) := by rw [comm E s]
    _ = s*(s*(E*R)) := by rw [assoc s E R]
    _ = (s*s)*(E*R) := (assoc _ _ _).symm
end B30
