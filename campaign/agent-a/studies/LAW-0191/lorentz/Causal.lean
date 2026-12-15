import Std
namespace Causal
set_option maxHeartbeats 9000000
-- Any nonzero Leibniz selection from a triangular array uses only its diagonal.
theorem diagonal {n : Nat} (f : Fin n → Fin n)
    (onto : ∀ j, ∃ k, f k = j)
    (upper : ∀ i, i.val ≤ (f i).val) (i : Fin n) : f i = i := by
  generalize hv : i.val = m
  induction m using Nat.strongRecOn generalizing i with
  | ind m ih =>
    obtain ⟨k,hk⟩ := onto i
    have h := upper k
    rw [hk] at h
    by_cases e : k.val < m
    · have eq := ih k.val e k rfl
      rw [eq] at hk
      subst k
      omega
    · have eq : k = i := Fin.ext (by omega)
      rw [← eq]
      exact hk.trans eq.symm

-- Support of all trace summands (R upper triangular, X,Y strictly upper).
theorem bubble (i j : Nat) (f : i ≤ j) (b : j ≤ i) : i = j := by omega
theorem contact (i j : Nat) (f : i ≤ j) (b : j < i) : False := by omega
theorem exchange (i j k l : Nat) (r : i ≤ j) (x : j < k)
    (s : k ≤ l) (y : l < i) : False := by omega

-- Small scalar controls for the positive completion.
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem diamond (x y l : Int) :
  l*(x*x+ (1+l)*y)*(x*x+(1+l)*y) =
  l*((x*x+y)*(x*x+y) + 2*l*y*(x*x+y)+l*l*y*y) := by poly
theorem nonnegative (x l : Int) (h : 0 ≤ l) : 0 ≤ l*x*x := by
  rw [Int.mul_assoc]
  apply Int.mul_nonneg h
  rcases Int.le_total 0 x with k|k
  · exact Int.mul_nonneg k k
  · have t := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
    rw [Int.neg_mul_neg] at t
    exact t

-- After D^T(W-conj W)D = i(D^T-D), a diagonal source contradicts
-- any nonzero real edge of D with zero reverse.
theorem source (forward backward noise : Int) (edge : forward ≠ 0)
    (dag : backward = 0) (comm : noise = backward-forward)
    (fixed : noise = 0) : False := by omega
theorem pair (a b c : Int) : 2*(a+c)*b = 2*a*b + 2*c*b := by poly
-- Matrix ring identity. A and B stand for D-adjoint and G-adjoint.
-- The same lemma with D,G exchanged propagates the constructed sources.
theorem transform {M : Type} [Mul M] [Sub M] (I D G A B : M)
    (assoc : ∀ a b c : M, a*b*c = a*(b*c))
    (left : ∀ a b c : M, a*(b-c) = a*b-a*c)
    (right : ∀ a b c : M, (a-b)*c = a*c-b*c)
    (lid : ∀ a : M, I*a = a) (rid : ∀ a : M, a*I = a)
    (f : G*D = I) (b : A*B = I) :
    A*(G-B)*D = A-D := by
  rw [left, right, assoc A G D, f, rid, b, lid]

#print axioms transform
#print axioms diagonal
#print axioms exchange
#print axioms diamond
#print axioms nonnegative
#print axioms source
end Causal
