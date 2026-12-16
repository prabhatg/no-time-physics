import Std

-- e0,e1,e2 are rival minus target at Q,4Q,16Q in common integer ticks.
-- L is the positive numerator and M the positive denominator of the tangent slope.
theorem lowerBound (e0 e1 e2 E L M gap : Int)
    (hL : 0 ≤ L) (hM : 0 ≤ M)
    (h0 : -E ≤ e0) (h1 : e1 ≤ E) (h2 : -E ≤ e2)
    (sep : gap + M*(e2-4*e1) ≤ L*(e1-4*e0)) :
    gap ≤ 5*(L*E+M*E) := by
  have h : e1-4*e0 ≤ E*5 := by omega
  have j : -(E*5) ≤ e2-4*e1 := by omega
  have p := Int.mul_le_mul_of_nonneg_left h hL
  have q := Int.mul_le_mul_of_nonneg_left j hM
  rw [← Int.mul_assoc] at p
  rw [Int.mul_neg, ← Int.mul_assoc] at q
  omega

theorem alternate (e0 e1 e2 E : Int)
    (h0 : e0 = -E) (h1 : e1-4*e0 = 5*E) (h2 : e2-4*e1 = -(5*E)) :
    e1 = E ∧ e2 = -E := by omega

-- Extra physical pole at t/epsilon. If epsilon=a/b and t=c/d,
-- t/epsilon ≥ 2 is exactly bc ≥ 2ad, for positive inputs.
theorem massive (a b c d : Nat) (h : 2*a*d ≤ b*c) :
    2*(d*a) ≤ c*b := by
  rwa [Nat.mul_comm d a, Nat.mul_comm c b, ← Nat.mul_assoc]

#print axioms lowerBound
#print axioms alternate
#print axioms massive
