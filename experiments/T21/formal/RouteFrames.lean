import Lean

namespace RouteFrames

universe u v

/-- A finite walk with oriented steps. Reverse moves may be included as edges. -/
inductive Walk {V : Type u} (edge : V → V → Prop) : V → V → Type u where
  | stay (x : V) : Walk edge x x
  | step {x y z : V} : Walk edge x y → edge y z → Walk edge x z

def transport {V : Type u} {M : Type v} {edge : V → V → Prop}
    (gate : V → V → M → M) {x y : V} : Walk edge x y → M → M
  | .stay _ => id
  | .step (y := w) p _ => fun m => gate w y (transport gate p m)

/-- A compatible frame at each site fixes the internal state on every walk. -/
theorem compatible_walk {V : Type u} {M : Type v} {edge : V → V → Prop}
    (gate : V → V → M → M) (frame : V → M → M)
    (ok : ∀ x y, edge x y → ∀ m, gate x y (frame x m) = frame y m)
    {x y : V} (p : Walk edge x y) (m : M) :
    transport gate p (frame x m) = frame y m := by
  induction p with
  | stay => rfl
  | step p h ih => exact (congrArg _ ih).trans (ok _ _ h _)

theorem same_endpoint {V : Type u} {M : Type v} {edge : V → V → Prop}
    (gate : V → V → M → M) (frame : V → M → M)
    (ok : ∀ x y, edge x y → ∀ m, gate x y (frame x m) = frame y m)
    {x y : V} (p q : Walk edge x y) (m : M) :
    transport gate p (frame x m) = transport gate q (frame x m) :=
  (compatible_walk gate frame ok p m).trans (compatible_walk gate frame ok q m).symm

end RouteFrames

#print axioms RouteFrames.compatible_walk
#print axioms RouteFrames.same_endpoint
