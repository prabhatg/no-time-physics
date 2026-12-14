import Std
namespace Record
-- Each observed event may be separated from the next by any finite number
-- of silent transitions. prefix state is read only at actual contacts.
variable {S E A : Type}
def execute (f : S → E → S) (s : S) (xs : List (Option E)) :=
  xs.foldl (fun r e => match e with | none => r | some event => f r event) s
def contacts (xs : List (Option E)) := xs.filterMap id

theorem eraseIdle (f : S → E → S) (s : S) (xs : List (Option E)) :
    execute f s xs = (contacts xs).foldl f s := by
  induction xs generalizing s with
  | nil => rfl
  | cons head tail ih =>
    cases head with
    | none => exact ih s
    | some a => exact ih (f s a)

theorem timingIndependent (f : S → E → S) (s : S) (xs ys : List (Option E))
    (h : contacts xs = contacts ys) : execute f s xs = execute f s ys := by
  rw [eraseIdle,eraseIdle,h]

theorem preserved (f : S → E → S) (read : S → A)
    (fixed : ∀ s e, read (f s e) = read s) (s : S) (xs : List (Option E)) :
    read (execute f s xs)=read s := by
  induction xs generalizing s with
  | nil => rfl
  | cons head tail ih =>
    cases head with
    | none => exact ih s
    | some a => exact (ih (f s a)).trans (fixed s a)

theorem swappedRelease (p : S → Bool) (x y : S) (same : x=y) (b : Bool) :
    ¬(p x=b ∧ p y=(!b)) := by
  subst y
  cases b <;> simp

#print axioms eraseIdle
#print axioms timingIndependent
#print axioms preserved
#print axioms swappedRelease
end Record
