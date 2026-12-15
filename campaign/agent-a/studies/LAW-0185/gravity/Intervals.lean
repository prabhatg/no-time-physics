import Std
namespace Intervals
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Coefficients of the exponential series, after clearing factorials.
theorem two (j : Int) :
  2+4*j+j*(j-1)=(j+1)*(j+2) := by poly
theorem four (j : Int) :
  6+54*j+48*j*(j-1)+8*j*(j-1)*(j-2)=(2*j+1)*(2*j+2)*(2*j+3) := by poly

-- Conditioning on one Bernoulli variable.
theorem thin (p g h : Int) : (1-p)*g+p*h-g=p*(h-g) := by poly
theorem thinSlope (p w g h : Int) :
  4*w*((1-p)*g+p*h-g)=4*p*w*(h-g) := by poly

-- Lorentz-boosted variance of the interior time, multiplied by 60.
theorem center (x y q : Int) :
  15*(x+y)*(x+y)+3*(x-y)*(x-y)-2*q=
  18*(x*x+y*y)+24*x*y-2*q := by poly

-- Twice the oscillator phase, stripping the common normalizer.
theorem phase (n w : Int) : 2*(n-w)-(-2*w)=2*n := by omega

-- The common density scale cancels between the two inverse couplings.
theorem scale (a b r s : Int) :
 (a*r)*(b*s)=(b*r)*(a*s) := by poly
theorem slopeSign (z : Int) (h : 4*z>27) : 72-36*z+171<0 := by omega
#print axioms two
#print axioms four
#print axioms thin
#print axioms thinSlope
#print axioms center
#print axioms phase
#print axioms scale
#print axioms slopeSign
end Intervals
