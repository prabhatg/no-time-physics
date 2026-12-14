/- No scalar assumptions are needed for this step.
   H x y represents y^T W'' x. B and S are the bundle and shape spaces.
   An exact compensator makes H (v,e) act only on the shape block.
   All vanishing statements use the same distinguished value z. -/
universe u v w
namespace Reciprocal
variable {B : Type u} {S : Type v} {K : Type w}
variable (H : B × S → B × S → K)
variable (symmetry : ∀ x y, H x y = H y x)
variable (z : K) (v : B) (e : S) (r : S → K)
variable (compensated : ∀ b s, H (v,e) (b,s) = r s)
include symmetry compensated in
theorem shapeConstraint (x : B) (s : S) (flat : ∀ y, H (x,s) y = z) :
    r s = z := by
  rw [← compensated x s, symmetry, flat]

include symmetry compensated in
theorem noPureNormal (response : r e ≠ z) :
    ¬ ∃ x : B, ∀ y, H (x,e) y = z := by
  rintro ⟨x, flat⟩
  exact response (shapeConstraint H symmetry z v e r compensated x e flat)
#print axioms shapeConstraint
#print axioms noPureNormal
end Reciprocal
