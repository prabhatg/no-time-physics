import Std

namespace G88

inductive Event (α : Type) where
  | hit (label : α)
  | spectator

def accepted {α : Type} : List (Event α) → List α
  | [] => []
  | .hit a :: es => a :: accepted es
  | .spectator :: es => accepted es

def evolve {α σ : Type} (update : σ → α → σ) : List (Event α) → σ → σ
  | [], s => s
  | .hit a :: es, s => evolve update es (update s a)
  | .spectator :: es, s => evolve update es s

theorem reduce_to_word {α σ : Type} (update : σ → α → σ) (es : List (Event α)) (s : σ) :
    evolve update es s = (accepted es).foldl update s := by
  induction es generalizing s with
  | nil => rfl
  | cons e rest ih =>
    cases e <;> simp [accepted, evolve, ih]

theorem same_ordered_exchanges {α σ : Type} (update : σ → α → σ)
    (p q : List (Event α)) (h : accepted p = accepted q) (s : σ) :
    evolve update p s = evolve update q s := by
  rw [reduce_to_word, reduce_to_word, h]

inductive Axis where | x | y
abbrev Amp := Int × Int × Int × Int

def kick : Amp → Axis → Amp
  | (a,b,c,d), .x => (15*a+8*d,15*b-8*c,15*c+8*b,15*d-8*a)
  | (a,b,c,d), .y => (15*a-8*c,15*b-8*d,15*c+8*a,15*d+8*b)

def numerator (word : List Axis) : Int :=
  let (_,_,c,d) := word.foldl kick (1,0,0,0)
  c*c+d*d

theorem ordered_receipts : numerator [.x,.y,.x] = 18305344 ∧
    numerator [.x,.x,.y] = 14618944 := by decide

theorem unequal_receipts_at_equal_count : numerator [.x,.y,.x] ≠ numerator [.x,.x,.y] := by decide

end G88
