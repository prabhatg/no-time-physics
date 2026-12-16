import Std
namespace Common
-- Cleared homogeneous width scaling at fixed residue and spectrum.
theorem scale (q k w n : Nat) (h : w=q*q*n) :
   (k*q)*(k*q)*n = k*k*w := by
  rw [h]
  ac_rfl
-- Identical static strengths are not sufficient.  Once a fixed heavy
-- channel is closed, changing the fraction of the light channel matters.
theorem distinguish (w x k : Nat) (h : w<x) (hp : 0<k) :
    k*(w*w) < k*(x*x) := by
  apply Nat.mul_lt_mul_of_pos_left _ hp
  exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left w (Nat.le_of_lt h)) (Nat.mul_lt_mul_of_pos_right h (by omega))
theorem uniqueTwo (a b c d : Int) (u : a+b=c+d) (v : 4*a+b=4*c+d) :
    a=c ∧ b=d := by omega
#print axioms scale
#print axioms distinguish
#print axioms uniqueTwo
end Common
