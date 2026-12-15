import Std
namespace Support

-- The label can contain both charged indices and any degeneracy indices.
-- The gate may include a momentum bin. The codomain for a weight
-- needs only additive zero. The energy order need only satisfy disjoint.
theorem noBelow {ι E W : Type} [LT E] [LE E] [Add E] [Zero W] [Add W]
    (zero : (0 : W) + 0 = 0) (disjoint : ∀ a b : E, a < b → b ≤ a → False)
    (ids : List ι) (e₁ e₂ : ι → E) (selected : ι → Prop)
    (edge : E) (threshold : ∀ i, selected i → edge ≤ e₁ i + e₂ i)
    (wt : ι → W) (supportBelow : ∀ i, wt i ≠ 0 →
        selected i ∧ e₁ i + e₂ i < edge) :
    (ids.map wt).foldr (· + ·) 0 = 0 := by
  induction ids with
  | nil => rfl
  | cons i tail ih =>
    have hi : wt i = 0 := by
      apply Classical.byContradiction
      intro nz
      obtain ⟨ok,small⟩ := supportBelow i nz
      exact disjoint _ _ small (threshold i ok)
    simp only [List.map_cons, List.foldr_cons, hi, ih, zero]

#print axioms noBelow
end Support
