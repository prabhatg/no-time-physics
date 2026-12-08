import Std

namespace G89

-- Kinds of factors determine a complete count law: required shifts followed by
-- independent Bernoulli factors. Phase-mark probabilities depend on count alone.
structure Shape where
  compulsory : Nat
  flags : Nat
deriving DecidableEq

def kernel (matter imitator : Bool) (links waits : Nat) : Shape :=
  let s := 2*links + waits
  let extra := if matter then 2*links + (if imitator then waits else 0) else 0
  ⟨s + extra,s⟩

theorem ordinary_ruler_unique (l d l' d' : Nat)
    (ha : 6*l+3*d = 6*l'+3*d') (hb : 10*l+3*d = 10*l'+3*d') :
    l = l' ∧ d = d' := by omega

theorem full_kernel_witness (matter : Bool) :
    kernel matter true 3 4 = kernel matter true 4 2 := by
  cases matter <;> decide

theorem no_unique_identifier (decoder : Shape → Shape → Nat) :
    ¬ (decoder (kernel false true 3 4) (kernel true true 3 4) = 3 ∧
       decoder (kernel false true 4 2) (kernel true true 4 2) = 4) := by
  intro h
  obtain ⟨ha,hb⟩ := h
  rw [full_kernel_witness false, full_kernel_witness true] at ha
  omega

end G89
