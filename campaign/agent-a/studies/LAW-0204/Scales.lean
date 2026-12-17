import Std
namespace Scales
-- Common denominator finite spectral weights. Allow interacting positive bins.
theorem positiveSum (xs : List Int) (h : ∀ x ∈ xs, 0 ≤ x) : 0 ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a l ih =>
    have ha := h a (by simp)
    have hl := ih (by intro x hx; exact h x (by simp [hx]))
    rw [List.sum_cons]
    omega
theorem strictLog (c : Int) (hc : c > 0) (xs : List Int)
    (h : ∀ x ∈ xs, 0 ≤ x) : -(c + xs.sum) < 0 := by
  have := positiveSum xs h
  omega
theorem tower (s d : Nat) (h : s+d > 0) : 0 < s+3*d := by omega
-- At each cut 0 ≤ b² ≤ 1. Clear the positive denominator of 5−2b².
theorem cut (n m : Nat) (h : n ≤ m) : 3*m ≤ 5*m-2*n := by omega
theorem minimax (u v a eps : Int)
    (h : -eps ≤ u+a) (g : v+4*a ≤ eps) : v-4*u ≤ 5*eps := by omega
theorem optimal (u v : Int) :
    5*u-(u+v) = -(v-4*u) ∧ 5*v-4*(u+v) = v-4*u := by omega
theorem localRival (k q z : Int) (h : k + 12*q*z = 0) :
    k + 16*q*z - 4*q*z = 0 := by
  simp only [Int.mul_assoc] at *
  omega
-- The 1/Q pole forces a drop ≥ 1/(2Q), even with arbitrary additive contact.
theorem massless (a b c x y q : Int) (h : y ≤ x)
    (h1 : a = c+2*q+x) (h2 : b = c+q+y) : q ≤ a-b := by omega
theorem diagonal (a b f : Int) (heq : a = b) : f*a+f*b=2*(f*a) := by
  rw [← heq]
  omega
#print axioms strictLog
#print axioms tower
#print axioms cut
#print axioms minimax
#print axioms optimal
#print axioms localRival
#print axioms massless
#print axioms diagonal
end Scales

namespace Scales
-- A finite probability quadrature with common denominator. Each x is t^-2
-- in fixed ticks. A centered square sum gives the variance lower bound.
def s1 (xs : List Int) := xs.sum
def s2 (xs : List Int) := (xs.map (fun x => x*x)).sum

theorem centered (xs : List Int) (a : Int) :
    2*a*s1 xs ≤ s2 xs + (xs.length : Int)*(a*a) := by
  unfold s1 s2
  induction xs with
  | nil => simp
  | cons x l ih =>
    have h : 0 ≤ (x-a)*(x-a) := by
      by_cases e : 0 ≤ x-a
      · exact Int.mul_nonneg e e
      · have j : x-a ≤ 0 := by omega
        have := Int.mul_nonneg (Int.neg_nonneg_of_nonpos j) (Int.neg_nonneg_of_nonpos j)
        simpa only [Int.neg_mul_neg] using this
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x a] at h
    simp only [List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, Int.add_mul, Int.one_mul, Int.mul_add]
    rw [Int.mul_assoc 2 a x]
    omega

theorem obstruction (p n : Int) (h : 0 ≤ p) (k : n < 0) : p ≠ n := by omega
#print axioms centered
#print axioms obstruction
end Scales
