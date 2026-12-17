import Std
namespace Color189
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.one_mul,Int.mul_one]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- An isotropic four-axis kernel has equal quadratic coefficients.
theorem gradient (a b c d : Int) :
  (2*a+8*b+8*c)+2*(2*b+8*c+8*d)=2*(a+6*b+12*c+8*d) := by omega

-- Pair Hessian at equal sharing (the difference is a square).
theorem sharing (k p : Int) :
   2*(k*k+(p-k)*(p-k))-p*p=(2*k-p)*(2*k-p) := by poly
theorem odd (k n : Int) : (2*k-(2*n+1))*(2*k-(2*n+1))≥1 := by
  have h : (2*k-(2*n+1))*(2*k-(2*n+1))≥0 := by
    by_cases h : 2*k-(2*n+1) ≥ 0
    · exact Int.mul_nonneg h h
    · have hneg : 0 ≤ -(2*k-(2*n+1)) := by omega
      simpa only [Int.neg_mul_neg] using Int.mul_nonneg hneg hneg
  have h2 : (2*k-(2*n+1))*(2*k-(2*n+1)) ≠ 0 :=
    Int.mul_ne_zero (by omega) (by omega)
  omega

-- Shift both component labels by one half, preserving the total.
theorem twist (k n : Int) :
    (2*k+1)+(2*(n-k-1)+1)=2*n := by omega

-- Tetrahedral feature sums in units of 1/81.
theorem tetra :
   81+6*81+12*9+8=683 ∧
   81+6*9+12+8=155 ∧ 2*81+8*9+8=242 ∧ 2*9+8+8=34 := by decide

-- At fixed total P=2p the squared gap and squared momentum both quadruple.
theorem kinematic (x y : Int) : (2*x)*(2*x)-(2*y)*(2*y)=4*(x*x-y*y) := by poly
-- A shift of the energy origin leaves the gap itself unchanged.
theorem rest (x y l : Int) : (x+l)*(x+l)-(y+l)*(y+l) =
    x*x-y*y+2*l*(x-y) := by poly
-- Cleared tail telescoper: (1+L(1-r)) - r (1+(L+1)(1-r)) = (L+1)(1-r)^2.
theorem tail (r l : Int) :
    (1+l*(1-r))-r*(1+(l+1)*(1-r))=(l+1)*(1-r)*(1-r) := by poly
theorem normstep (a b c d : Nat) (h : a≤b) (g : c≤d) : a*c≤b*d :=
    Nat.mul_le_mul h g
#print axioms gradient
#print axioms sharing
#print axioms odd
#print axioms twist
#print axioms tetra
#print axioms kinematic
#print axioms rest
#print axioms tail
#print axioms normstep
end Color189
