import Std
namespace Null
-- Coordinates in units of 1/Q. u is the nonnegative slab coordinate of a past event.
-- The tested wave is (u-d) times a unit Weyl eigenvector.
def input (d : Nat) : List Nat → Nat
  | [] => 0
  | u::us => (d-u)*(d-u) + input d us

theorem inputBound (d : Nat) (us : List Nat) :
    input d us ≤ us.length*(d*d) := by
  induction us with
  | nil => simp [input]
  | cons u tail ih =>
    have b := Nat.mul_le_mul (Nat.sub_le d u) (Nat.sub_le d u)
    simp only [input, List.length_cons, Nat.succ_mul]
    omega

-- L squared norm bounded by m/a. Output affine test reads h+h, in the same units.
theorem nearNull (d m a h : Nat) (us : List Nat)
    (op : a*((h+h)*(h+h)) ≤ m*input d us) :
    a*((h+h)*(h+h)) ≤ m*(us.length*(d*d)) :=
  Nat.le_trans op (Nat.mul_le_mul_left _ (inputBound d us))

theorem obstruction (d h : Nat) (us : List Nat)
    (small : us.length*(d*d) < (h+h)*(h+h)) :
    ¬ ((h+h)*(h+h) ≤ input d us) := by
  have := inputBound d us
  omega

-- Lower bound from a nuclear dual with squared error E, row count r.
theorem separation (F cost r E z : Nat)
    (part : cost < F) (gap : 4*r*E < (F-cost)*(F-cost))
    (err : z*z ≤ 4*r*E) : cost+z < F := by
  apply Nat.lt_of_not_ge
  intro bad
  have v : F-cost ≤ z := by omega
  have := Nat.mul_le_mul v v
  omega

-- Product of diagonal terms of a unit triangular operator.
theorem diagonal (d : Nat) : (List.replicate d (1 : Nat)).foldr (· * ·) 1 = 1 := by
  induction d with
  | zero => simp
  | succ d ih => simp [List.replicate_succ, ih]
#print axioms nearNull
#print axioms separation
end Null

namespace Null
-- Any fixed finite input power is defeated by at least one integral
-- boost factor b = exp(rapidity). h is the positive cleared step.
theorem boost (h power : Nat) (pos : 0 < h) :
    ∃ b : Nat, 1 ≤ b ∧ power < (b*(h+h))*(b*(h+h)) := by
  let b := power+1
  have u : b ≤ b*(h+h) := by
    have r := Nat.mul_le_mul_left b (show 1 ≤ h+h by omega)
    simpa using r
  have v := Nat.mul_le_mul u (show 1 ≤ b*(h+h) by omega)
  exact ⟨b, by omega, by simpa using (Nat.lt_of_lt_of_le (show power < b*1 by simp [b]) v)⟩
theorem jointTest (inp outp other : Nat) (contra : outp + other ≤ inp)
    (witness : inp < outp) : False := by omega
#print axioms boost
end Null
