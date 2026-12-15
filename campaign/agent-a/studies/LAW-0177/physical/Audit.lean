import Std

namespace PhysicalAudit

-- Nonnegative integer weights stand for common-denominator masses.
-- Pointwise equality of joint amplitudes and sequential weights after squaring.
def full (path : List (Int × Int)) : Int :=
  path.foldr (fun z acc => (z.1*z.1 + z.2*z.2)*acc) 1
def multiply (z w : Int × Int) : Int × Int :=
 (z.1*w.1-z.2*w.2,z.1*w.2+z.2*w.1)
def norm (z : Int × Int) := z.1*z.1+z.2*z.2
theorem multNorm (z w : Int × Int) :
    norm (multiply z w) = norm z * norm w := by
  simp only [multiply, norm]
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

theorem pathLaw (path : List (Int × Int)) :
    norm (path.foldr multiply (1,0)) = full path := by
  induction path with
  | nil => rfl
  | cons z zs ih =>
    rw [List.foldr_cons, multNorm, ih]
    rfl

-- Shared conditional outcomes cannot signal by marginalization.
theorem marginal (p : Nat) (q : List Nat) :
    (q.map (p * ·)).sum = p * q.sum := by
  induction q with
  | nil => simp
  | cons y ys ih => simp [ih, Nat.mul_add]

theorem noSignal (p : Nat) (q r : List Nat) (h : q.sum = r.sum) :
    (q.map (p * ·)).sum = (r.map (p * ·)).sum := by
  rw [marginal, marginal, h]

theorem triangleNeutral (a b c t : Int) :
    (a+t)-(b+t)=a-b ∧ (b+t)-(c+t)=b-c := by omega

end PhysicalAudit
