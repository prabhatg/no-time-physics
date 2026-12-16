import Std
namespace Feedback

-- For a product of charge powers crossing one link, the two second
-- derivatives and the cross term are exactly the net contact.
theorem contact (j k : Int) :
    (j+k)*(j+k) = j*j + k*k + 2*(j*k) := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm]
  omega

-- An internal edge preserves the charge of every flavor.
theorem incidence (x y n : Int) : (x+n)+(y-n)=x+y := by omega

-- Every integer change of zero total can be built from transfers along
-- a chain. Its jth current is a partial sum, with last endpoint fixed.
def flows (start : Int) : List Int → List Int
| [] => []
| x :: xs => (start+x)::flows (start+x) xs

def back (start : Int) : List Int → List Int
| [] => []
| x :: xs => (x-start)::back x xs

def terminal (start : Int) : List Int → Int
| [] => start
| x :: xs => terminal x xs

theorem restoration (l : List Int) (start : Int) :
    back start (flows start l) = l := by
  induction l generalizing start with
  | nil => rfl
  | cons a t ih => simp [flows, back, ih]; omega

theorem boundary (l : List Int) (start : Int) :
    terminal start (flows start l) = start + l.sum := by
  induction l generalizing start with
  | nil => simp [flows, terminal]
  | cons a t ih =>
    simp only [flows, terminal, ih, List.sum_cons]
    omega

theorem matched (l : List Int) (balance : l.sum = 0) :
    terminal 0 (flows 0 l) = 0 := by rw [boundary, balance]; decide

-- Finite weighted Cauchy inequalities after clearing all denominators.
theorem gram (x y u v : Int) :
    (x*x+y*y)*(u*u+v*v) - (x*u+y*v)*(x*u+y*v) =
      (x*v-y*u)*(x*v-y*u) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- Tangent lower bound 1/y >= 2/b - y/b², y=1+loop count.
theorem tangent (y b : Int) : b*b ≥ (b+b-y)*y := by
  have z : 0 ≤ (b-y)*(b-y) := by
    by_cases e : b-y ≥ 0
    · exact Int.mul_nonneg e e
    · have nz : 0 ≤ -(b-y) := by omega
      have r := Int.mul_nonneg nz nz
      simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using r
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_comm] at z ⊢
  omega

-- Poisson injection after a reversed marked loop has been inserted.
-- Denominator weight d, loop activity p/q, reverse count expectation
-- represented by n/d. h is the Wilson numerator.
theorem injection (d h n p q : Int)
    (d0 : 0 < d) (h0 : 0 ≤ h)
    (activity : q*n ≤ p*d)
    (jensen : p*(d*d) ≤ q*(h*(d+n))) :
    p*d ≤ h*(q+p) := by
  · have r := Int.mul_le_mul_of_nonneg_left activity h0
    rw [Int.mul_left_comm h, Int.mul_left_comm h p] at r
    rw [Int.mul_add, Int.mul_add q] at jensen
    refine Int.le_of_mul_le_mul_right ?_ d0
    · rw [Int.mul_assoc, Int.mul_add h, Int.add_mul,
          Int.mul_assoc h q, Int.mul_left_comm h q,
          Int.mul_assoc h p, Int.mul_left_comm h p]
      omega

-- Nonnegative scalar histories. Both possible routes have bounded
-- individual weight if only one remains in the finite box.
theorem clipped (s t c : Int) (weight : s+t ≤ 1) (price : 1 ≤ 2*c) :
    s+t ≤ 2*c := by omega

-- One inspected two-step block, 48 turns and 16 other continuations.
theorem plate (unit cost : Nat) :
    16*unit+48*cost=16*(unit+3*cost) := by omega

theorem iterate (f : Nat → Nat) (n d : Nat)
    (next : ∀ j, f (j+1)*d ≤ f j*n) (k : Nat) :
    f k*d^k ≤ f 0*n^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h := Nat.mul_le_mul_right (d^k) (next k)
    have l := Nat.mul_le_mul_right n ih
    rw [Nat.mul_right_comm (f k) n (d^k)] at h
    rw [Nat.pow_succ, Nat.pow_succ, ←Nat.mul_assoc, ←Nat.mul_assoc, Nat.mul_right_comm (f (k+1)) (d^k) d]
    exact Nat.le_trans h l
#print axioms contact
#print axioms matched
#print axioms restoration
#print axioms gram
#print axioms tangent
#print axioms injection
#print axioms plate
#print axioms iterate
end Feedback
