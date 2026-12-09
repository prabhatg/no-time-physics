prelude
import Init.Prelude

namespace ClockRecords

universe u v w

def advance {State : Type u} {Contact : Type v} (update : State → Contact → State) :
    List Contact → State → State
  | .nil, state => state
  | .cons a tail, state => advance update tail (update state a)

theorem transferAlongWord {State : Type u} {Contact : Type v}
    (positive negative : State → Contact → State) (reflect : State → State)
    (contactLaw : ∀ (s : State) (a : Contact),
      Eq (negative (reflect s) a) (reflect (positive s a))) :
    (word : List Contact) → (s : State) →
    Eq (advance negative word (reflect s)) (reflect (advance positive word s))
  | .nil, _ => rfl
  | .cons a tail, s =>
    Eq.trans (congrArg (advance negative tail) (contactLaw s a))
      (transferAlongWord positive negative reflect contactLaw tail (positive s a))

theorem recordObstruction {History : Type u} {Record : Type v} {Reading : Type w}
    (record : History → Record) (reading : History → Reading) (a b : History)
    (shared : Eq (record a) (record b)) (apart : Not (Eq (reading a) (reading b)))
    (predict : Record → Reading) :
    Not (∀ h, Eq (predict (record h)) (reading h)) :=
  fun fits => apart (Eq.trans (Eq.symm (fits a)) (Eq.trans (congrArg predict shared) (fits b)))

end ClockRecords

#check ClockRecords.transferAlongWord
#check ClockRecords.recordObstruction
