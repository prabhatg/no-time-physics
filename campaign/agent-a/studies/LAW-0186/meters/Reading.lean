import Std
namespace Reading
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Numerator in C1−C2 after factoring out exp(−E).
theorem spectral (x b : Int) :
    x+x*x*b-(x*x+x*b)=x*(1-x)*(1-b) := by poly

theorem rate_bound (p q : Int) :
    (p*p+q*q)-2*p*q = (p-q)*(p-q) := by poly

-- Swapping a and b reverses an odd cubic.
theorem reversed (a b : Int) :
    (a-b)*(a-b)*(a-b) = -((b-a)*(b-a)*(b-a)) := by poly

-- If the prepared measurement predicts a positive lower bound,
-- no one common commutator realizes both continuations at this pair.
theorem incompatible (z u v r : Int)
    (h : 2*(800*u-1000*v-108*z) ≤ 100*r)
    (p : 800*u-1000*v-108*z > 0) (static : r=0) : False := by omega

-- Local gain freedom after normalization.
theorem rescale (a b u v w : Int) :
    (a*b*u)*(a*b*u)*v*w=u*u*(a*a*v)*(b*b*w) := by poly

-- Coefficients of one positive-averaging scalar hop.
theorem diagonal (n : Int) (h : 0 < n) : n < 4*n := by omega

-- A causal nesting record would force both witness counts to zero.
theorem veto (a b : Nat) (h : 0 < a+b) : ¬(a=0 ∧ b=0) := by omega

-- At a readout exceeding twice the true separation, relative error is ≥1.
theorem relative (p z : Nat) (h : 2*z ≤ p) : z*z ≤ (p-z)*(p-z) := by
  exact Nat.mul_le_mul (by omega) (by omega)

#print axioms spectral
#print axioms rate_bound
#print axioms reversed
#print axioms incompatible
#print axioms rescale
#print axioms diagonal
#print axioms veto
#print axioms relative
end Reading
