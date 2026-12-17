import Std
namespace Ball
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
theorem projection (a b c d : Int) :
 (a*a+b*b)*(c*c+d*d)=(a*c+b*d)*(a*c+b*d)+(a*d-b*c)*(a*d-b*c) := by poly
theorem squareChord (a b p y : Int) :
 ((a*y+b*p)+(a*y+b*p))*(a*p-b*y)=(a*a-b*b)*(p*y+y*p)-(a*b+b*a)*(y*y-p*p) := by poly
theorem norm (a b p y : Int) :
 (a*y+b*p)*(a*y+b*p)-(a*p-b*y)*(a*p-b*y)=(a*a-b*b)*(y*y-p*p)+(a*b+b*a)*(p*y+y*p) := by poly
theorem dyadic (a b c : Int) :
 (a*b+b*a)*c-(a*a-b*b)*(b+b)=(b+b)*(a*(c-a)+b*b) := by poly
theorem remainder (q t : Int) :
 ((q+q+q)-t)*(((q+q+q)-(t+t+t+t))-((q+q+q)-t)) +
 (q*t+q*t+q*t+q*t+q*t+q*t+q*t+q*t+q*t)=t*t+t*t+t*t := by poly
theorem amplification (x y : Int) (h : 135≤4*x+16*y) : 27≤4*x ∨ 27≤4*y := by omega
theorem hidden (xx xy yy : Int) (h : xx=0) (g : yy=0) : xx+xy+xy+yy=2*xy := by omega
theorem twoSizes (a b : Int) (h : a+b=0) (g : 2*a+b=0) : a=0 ∧ b=0 := by omega
#print axioms projection
#print axioms squareChord
#print axioms norm
#print axioms dyadic
#print axioms remainder
#print axioms amplification
#print axioms hidden
#print axioms twoSizes
end Ball
