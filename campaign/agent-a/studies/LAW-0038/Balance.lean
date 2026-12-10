import Std
namespace Ledger

-- Each accepted local reaction has a signed magnitude. A refusal contributes zero.
inductive Action where
  | a (k : Int) | b (k : Int) | r (k : Int) | s (k : Int) | denied

def advance : Action → Int × Int × Int × Int
  | .a k => (k,0,0,k)
  | .b k => (0,k,0,-k)
  | .r _ => (0,0,0,0)
  | .s k => (0,0,k,-k)
  | .denied => (0,0,0,0)

def total : List Action → Int × Int × Int × Int
  | [] => (0,0,0,0)
  | h::tail =>
    let (a,b,s,z) := advance h
    let (a',b',s',z') := total tail
    (a+a', b+b', s+s', z+z')

theorem balance (xs : List Action) :
    (total xs).1 - (total xs).2.1 = (total xs).2.2.2 + (total xs).2.2.1 := by
  induction xs with
  | nil => decide
  | cons h tail ih =>
    generalize eq : total tail = t at ih
    obtain ⟨a,b,s,z⟩ := t
    simp at ih
    cases h <;> simp [total, advance, eq] <;> omega

-- Two private reversible changes have no strictly positive universal gross weight.
theorem privateLoop (forward back : Int) (nonneg : 0 ≤ forward)
    (nonneg' : 0 ≤ back) (noOtherMark : forward + back = 0) :
    forward = 0 ∧ back = 0 := by omega

-- A discrepancy increment is a difference of endpoint values iff it vanishes
-- on all loops of a strongly connected directed graph. Parallel edges allowed.
variable {V : Type} (edge : V → V → Int → Prop)
inductive Walk : V → V → Int → Prop where
  | nil (x : V) : Walk x x 0
  | push {x y z : V} {a b : Int} :
      edge x y a → Walk y z b → Walk x z (a+b)

theorem cat {x y z : V} {a b : Int} (p : Walk edge x y a)
    (q : Walk edge y z b) : Walk edge x z (a+b) := by
  induction p with
  | nil => simpa using q
  | push h _ ih =>
    rw [Int.add_assoc]
    exact Walk.push h (ih q)

theorem endpoint (root : V)
    (conn : ∀ x y, ∃ k, Walk edge x y k) :
    (∀ x w, Walk edge x x w → w = 0) ↔
    (∃ f : V → Int, ∀ x y w, edge x y w → w = f y - f x) := by
  constructor
  · intro closed
    let f := fun y => Classical.choose (conn root y)
    have path : ∀ y, Walk edge root y (f y) :=
      fun y => Classical.choose_spec (conn root y)
    refine ⟨f, ?_⟩
    intro x y w h
    obtain ⟨k, back⟩ := conn y root
    have c1 := closed root _ (cat edge (path x) (Walk.push h back))
    have c2 := closed root _ (cat edge (path y) back)
    omega
  · rintro ⟨f,h⟩
    have telescopes : ∀ x y w, Walk edge x y w → w = f y - f x := by
      intro x y w p
      induction p with
      | nil => omega
      | push u _ ih =>
        have := h _ _ _ u
        omega
    intro x w p
    have := telescopes x x w p
    omega
end Ledger
