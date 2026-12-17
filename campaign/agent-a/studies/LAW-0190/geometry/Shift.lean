import Std
namespace Shift
set_option maxHeartbeats 5500000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Factor out the common 3/2. Hkin−sum T is probability of two or more active axes.
theorem multi (a b c d : Int) :
  1-(1-a)*(1-b)*(1-c)*(1-d)
  -(a*(1-b)*(1-c)*(1-d)+(1-a)*b*(1-c)*(1-d)
   +(1-a)*(1-b)*c*(1-d)+(1-a)*(1-b)*(1-c)*d)
  = a*(b+(1-b)*(c+(1-c)*d))+(1-a)*(b*(c+(1-c)*d)+(1-b)*c*d) := by poly

-- Sum of four lapses
theorem axes (a b c d h : Int) :
  (-h+4*a)+(-h+4*b)+(-h+4*c)+(-h+4*d) =
    -4*(h-(a+b+c+d)) := by poly

-- Reduced Ward derivative of the rest bubble integrand, t=tanh(E/2)^2
theorem logarithmic (t : Int) :
  (1-2*t)*(1+t)-(1-t)*(1-t)=t-3*t*t := by poly

-- Difference of responses at the same flat action.
theorem pole (W U F Q t : Int)
    (raw : W*F = Q) (sub : W*U = Q-t) : W*(F-U)=t := by
  rw [Int.mul_sub]; omega

-- Contact variation enters once after dividing by lapse.
theorem contact (w a b : Int) : w*w*a-w*b=w*(w*a-b) := by poly

-- Difference of squared counterterms after matching b=x−2uJ.
theorem density (s x u j : Int) :
    (s-(x-2*u*j))*(s-(x-2*u*j))-(x-(x-2*u*j))*(x-(x-2*u*j))
    = (s-x)*(s-x)+4*u*j*(s-x) := by poly

theorem preemption (F penalty weak : Int) (negative : weak<0)
    (cost : 0 ≤ penalty) (split : F+penalty=weak) : F<0 := by omega

-- Exact Ward correction at a rest pole requires a contact variation of the given sign
theorem need (A Q D d : Int) (slope : D<Q) (pos : 0<A)
    (fit : D=Q-A*d) : 0<d := by
  by_cases h : 0<d
  · exact h
  · have hu := Int.mul_nonneg (a := A) (b := -d) (by omega) (by omega)
    rw [Int.mul_neg] at hu
    omega

theorem triangle (h x y : Int) : (h+y)-(h+x) = y-x := by omega
#print axioms triangle
#print axioms multi
#print axioms axes
#print axioms logarithmic
#print axioms pole
#print axioms contact
#print axioms density
#print axioms preemption
#print axioms need
end Shift
