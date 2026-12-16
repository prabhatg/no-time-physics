import Std
namespace Pointer
theorem sum_bound (m h d p q : Nat) (a : m ≤ h) (b : p ≤ q) :
    m+d*p ≤ h+d*q := Nat.add_le_add a (Nat.mul_le_mul_left d b)
theorem silent (v n : Nat) : v^(n+1)=v^n*v := by rw [Nat.pow_succ]
theorem envelope (x y a b : Nat) (f : x≤a) (g : y≤b) : x*y ≤ a*b :=
    Nat.mul_le_mul f g
#print axioms sum_bound
#print axioms silent
#print axioms envelope
end Pointer
