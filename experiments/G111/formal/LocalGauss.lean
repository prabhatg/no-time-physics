import Std.Tactic

def parity (left right matter : Bool) := xor (xor left right) matter

theorem jointFlip (l e r n m : Bool) :
  parity l (!e) (!n) = parity l e n ∧ parity (!e) r (!m) = parity e r m := by
  cases l <;> cases e <;> cases r <;> cases n <;> cases m <;> decide
