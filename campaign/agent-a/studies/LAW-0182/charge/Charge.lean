import Std
namespace Strip
-- Signed total momentum factors as the product of two Z2 signs.
def combine (x y : Bool) : Bool := x == y

theorem resolve (carrier record : Bool) :
    combine (combine carrier record) record = carrier := by
  cases carrier <;> cases record <;> rfl

theorem slide (carrier record : Bool) :
    combine (!carrier) (!record) = combine carrier record := by
  cases carrier <;> cases record <;> rfl

-- A sharp initial field, even before applying an optional tag.
def arm (u v : Int) (b : Bool) :=
  if b then (u - 1,v) else (u,v + 1)

theorem distinct (u v : Int) : arm u v true ≠ arm u v false := by
  simp [arm] <;> omega

-- Gauge invariant correction on second branch. Changes both links by -1.
def correct (w : Int × Int) := (w.1 - 1, w.2 - 1)

theorem erase (u v : Int) : correct (arm u v false) = arm u v true := by
  simp [correct,arm]

theorem unchanged (w : Int × Int) :
    (correct w).1 - (correct w).2 = w.1 - w.2 := by
  simp [correct]
  omega
end Strip
