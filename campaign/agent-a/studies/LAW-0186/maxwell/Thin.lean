import Std
namespace Thin
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem ward (x y a b : Int) : (a-x)+(y-a)-((b-x)+(y-b))=0 := by omega

-- Extending the sum of squared path differences by one path of value h.
theorem pair_add (n q s h : Int) :
 (n+1)*(q+h*h)-(s+h)*(s+h) =
 n*q-s*s + (q-2*s*h+n*h*h) := by poly

-- Coefficient reduction in the binomial thinning expectation.
theorem choosePair (n k p q : Int)
    (h : n*(n-1)*p = k*(k-1)*q) :
    n*(n-1)*p*2 = k*(k-1)*q*2 := by rw [h]

-- Moment cancellations at the lower endpoint.
theorem moments :
 let a : Int := -28
 let b : Int := 96
 let c : Int := -108
 let d : Int := 40
 a+b+c+d=0 ∧ 480*a+560*b+630*c+693*d=0 ∧
    3*a+4*b+5*c+6*d=0 ∧ 330*a+500*b+685*c+882*d=60 := by decide

theorem elect (u v r t : Int) (h : u=(t+1)*(t+1)-r*r)
    (k : v=(1-t)*(1-t)-r*r) : u-v=4*t := by
  rw [h,k]
  poly

-- Two shared endpoints with one near-null leg on each side.
theorem product (a b c d : Int) :
 (a+b)*(a+b)-(c+d)*(c+d) =
 (a*a-c*c)+(b*b-d*d)+2*(a*b-c*d) := by poly

-- Count exponents in dominant correction and variance, multiplied by 2 and 4.
theorem regime (a b : Int) (h : a > 0) (k : 3*a < b) :
  2*a-b < 0 ∧ 3*a-b < 0 ∧ -a < 0 := by omega

#print axioms ward
#print axioms pair_add
#print axioms regime
end Thin
