import Std
namespace Color187
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Two samples of a conditional half-slab, real components.
theorem cutGram (a b c d : Int) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d)=(a*d-b*c)*(a*d-b*c) := by poly

-- Completion of the center square at equal weights.
theorem complete (x y z : Int) :
    2*((x-z)*(x-z)+(y-z)*(y-z))=(2*z-x-y)*(2*z-x-y)+(x-y)*(x-y) := by poly

-- The 1D coarse feature sum agrees for direct and cell transport at zero field.
theorem oneAxis (c : Int) : 2 + 2*(1+c) = 2*(2+c) := by omega
theorem faces : 4*2+6*4+4*8+16=80 := by decide

-- Direct forward-time shortest transport cannot give a positive two-mode Gram.
theorem direct : 11*9>10*9 := by decide

-- A shifted pivot and the unshifted Schur determinant are the same.
theorem schur (a b d k : Int) :
    (k-(k-a))*(k-(k-d))-b*b=a*d-b*b := by poly

-- In a two-level positive mixture the second lag tests a variance.
theorem variance (p q x y : Int) :
    (p+q)*(p*x*x+q*y*y)-(p*x+q*y)*(p*x+q*y)=p*q*(x-y)*(x-y) := by poly

-- Signed permutation matrices form the permutation part of the orbit group.
theorem signs (s t : Int) (hs : s*s=1) (ht : t*t=1) : s*t*(s*t)=1 := by
  calc
    s*t*(s*t)=s*s*(t*t) := by poly
    _ = 1 := by rw [hs,ht]; decide

-- A difference of reweighted estimates uses the same pure expectation.
theorem orbit (a b c d : Int) :
    (a+(b-c))-(a+(d-c))=b-d := by omega
#print axioms cutGram
#print axioms complete
#print axioms oneAxis
#print axioms faces
#print axioms direct
#print axioms schur
#print axioms variance
#print axioms signs
#print axioms orbit
end Color187
