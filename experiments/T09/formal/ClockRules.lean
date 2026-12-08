import Lean

namespace ClockRules

universe u v w

def Attained {Route : Type u} {X : Type v} (A : Route → X) :=
  { x : X // ∃ t, A t = x }

def measured {Route : Type u} {X : Type v} (A : Route → X) (t : Route) :
    Attained A :=
  ⟨A t, t, rfl⟩

/-- A transfer exists on attained readings exactly when B is constant on A's fibers. -/
theorem transfer_iff {Route : Type u} {X : Type v} {Y : Type w}
    (A : Route → X) (B : Route → Y) :
    (∃ F : Attained A → Y, ∀ t, B t = F (measured A t)) ↔
    (∀ s t, A s = A t → B s = B t) := by
  constructor
  · intro h s t hst
    obtain ⟨F, hF⟩ := h
    have hm : measured A s = measured A t := Subtype.ext hst
    exact (hF s).trans ((congrArg F hm).trans (hF t).symm)
  · intro h
    refine ⟨fun x => B (Classical.choose x.property), ?_⟩
    intro t
    exact h t _ (Classical.choose_spec (measured A t).property).symm

def sumTerms {X : Type u} (add : X → X → X) (z : X) : List X → X
  | [] => z
  | x :: xs => add x (sumTerms add z xs)

/-- A common proportionality relation passes through any finite sum of matched
    local terms, even when individual contributions vanish. -/
theorem scale_sum {X : Type u} (scale : X → X) (add : X → X → X) (z : X)
    (hz : scale z = z) (ha : ∀ x y, scale (add x y) = add (scale x) (scale y))
    (terms : List X) :
    sumTerms add z (terms.map scale) = scale (sumTerms add z terms) := by
  induction terms with
  | nil => exact hz.symm
  | cons x xs ih =>
    change add (scale x) (sumTerms add z (xs.map scale)) = scale (add x (sumTerms add z xs))
    rw [ih, ha]

/-- A subspace invariant under the generator contains every generator power of a
    launch in that subspace. This lemma does not construct the generator. -/
theorem invariant_powers {State : Type u} (allowed : State → Prop)
    (step : State → State) (power : Nat → State)
    (base : allowed (power 0))
    (recurs : ∀ n, power (n + 1) = step (power n))
    (closed : ∀ s, allowed s → allowed (step s)) :
    ∀ n, allowed (power n) := by
  intro n
  induction n with
  | zero => exact base
  | succ n ih =>
    rw [recurs n]
    exact closed _ ih

end ClockRules

#print axioms ClockRules.transfer_iff
#print axioms ClockRules.scale_sum
#print axioms ClockRules.invariant_powers
