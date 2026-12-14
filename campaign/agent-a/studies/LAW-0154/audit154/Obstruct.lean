import Std
namespace Local154

-- The image of the outer product is injective in the S43 obstruction space.
theorem outerZero {K I J W : Type} [Zero K] [Mul K] [Zero W]
    (noZD : ∀ x y : K, x*y = 0 → x=0 ∨ y=0)
    (f : (I → J → K) → W)
    (ker : ∀ a, f a = 0 → ∀ i j, a i j = 0)
    (x : I → K) (y : J → K)
    (obs : f (fun i j => x i * y j) = 0) :
    (∀ i, x i = 0) ∨ (∀ j, y j = 0) := by
  by_cases h : ∀ i, x i = 0
  · exact Or.inl h
  · right
    obtain ⟨i,hi⟩ := Classical.not_forall.mp h
    intro j
    exact (noZD _ _ (ker _ obs i j)).resolve_left hi

-- A current out of slot 3 must first go to 1 then to 4.
theorem flow (x13 x15 x31 x34 x35 x41 demand : Nat)
    (h : demand > 0)
    (slot3 : x13 = x31+x34+x35+demand)
    (slot1 : x13+x15 = x31+x41) :
    x13 ≥ demand ∧ x41 ≥ demand ∧ x41 > 0 := by omega

-- With integral arc parameters, extra positive-degree insertions are later.
theorem later (p q r : Nat) (h : 0 < r) :
    p+q < p+q+r := by omega

#print axioms outerZero
#print axioms flow
#print axioms later
end Local154
