import Std
namespace Ledger
set_option maxHeartbeats 4000000
macro "poly166" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Integer polynomial parts, after clearing denominators.
theorem photon (u d l t a g x : Int) :
 (8*u+2*d+6*l+2*t+6*a+6*x)-8*(u+d+t+3*g)
 =6*(l-d+a-t+x-4*g) := by omega
theorem weak (u d t a j p g s : Int) :
 2*j+p+a+s-(u+d+t+3*g)=a-t+2*j+p-3*g+s-u-d := by omega
theorem deficit (k m r : Int) (h : 4*k ≥ 2*(3*k+m)-3*m-r) : m+r ≥ 2*k := by omega
theorem rephase (b x h : Int) : (b-h)+(x+h)=b+x := by omega
theorem pair (t d : Int) (h : t=d) : 2*(d-t)=0 ∧ d-t=0 := by omega
theorem orbitRank : (18:Int)+52-70=0 ∧ (18:Int)+26-36=8 := by decide
theorem alignment (a b m n : Int) : m*b+n*(-a)= -(a*n-b*m) := by poly166
theorem radial (x y : Int) : x*x+y*y-(x-y)*(x-y)=x*y+x*y := by poly166
theorem crest (s c x v a : Int) : (s*x+2*c*v+s*a)-(s*x)=2*c*v+s*a := by omega
theorem product (e v a b : Int) :
  2*(e*v*a)*(e*v*b)=(2*e*e*v*v)*(a*b) := by ac_rfl
theorem rankOne (a b c d : Int) : (a*b)*(c*d)=(a*d)*(c*b) := by ac_rfl
theorem transfer (p q a : Int) :
  (p*a)*(p*a)*(q*q)=(q*a)*(q*a)*(p*p) := by ac_rfl
theorem velocity (v a b : Int) : (v*a-v*b)=v*(a-b) := by rw [Int.mul_sub]
theorem force (v s a b : Int) :
  v*v+(v*s)*(v*a)+v*v+(v*s)*(v*b)=v*v*((1+1)+s*(a+b)) := by poly166
theorem matched (a b : Int) :
 (1+a*a)*(1+b*b)-(1+a*b)*(1+a*b)=(a-b)*(a-b) := by poly166
theorem diff (a b : Int) :
 (1+a*a)-(1+a*b)-(1+a*b)+(1+b*b)=(a-b)*(a-b) := by poly166
theorem gram (v w a b : Int) :
 (v*v+w*w)*(a*a+b*b)-(v*a+w*b)*(v*a+w*b)=(v*b-w*a)*(v*b-w*a) := by poly166
theorem twoPlane (a b c d : Int) :
 (1+a*a+b*b)*(1+c*c+d*d)-(1+a*c+b*d)*(1+a*c+b*d)=
 (a-c)*(a-c)+(b-d)*(b-d)+(a*d-b*c)*(a*d-b*c) := by poly166
theorem cancelUnit (a b c d : Int) :
 (1+a*c)-(1+b*c)-(1+a*d)+(1+b*d)=(a-b)*(c-d) := by poly166
theorem spin (p q a b : Int) :
 (a*p)*(b*q)=(a*q)*(b*p) := by ac_rfl
theorem endpoint (j k a b : Int) : (j*a+k*b)*(j*a+k*b)+(j*b-k*a)*(j*b-k*a)=
 (a*a+b*b)*(j*j+k*k) := by poly166
theorem addOffset (a b c : Int) : (a+c)-(b+c)=a-b := by omega
theorem branch (p s : Int) (h : p*p=s*s) : p=s ∨ p= -s := by
 have e : (p-s)*(p+s)=0 := by
  calc
   _ = p*p-s*s := by poly166
   _ = 0 := by omega
 rcases Int.mul_eq_zero.mp e with h1|h1 <;> omega
theorem volume (v p h : Int) (hv : v>0) (e : v*(p+h)=0) : h= -p := by
 have q := (Int.mul_eq_zero.mp e).resolve_left (Int.ne_of_gt hv)
 omega
theorem squareRoot (s d : Int) (hd : d≠0) : s*s+d≠s*s := by omega
theorem event (a b c : Int) : (b-a)+(c-b)=c-a := by omega
#print axioms photon
#print axioms weak
#print axioms deficit
#print axioms rephase
#print axioms pair
#print axioms orbitRank
#print axioms alignment
#print axioms radial
#print axioms crest
#print axioms product
#print axioms rankOne
#print axioms transfer
#print axioms velocity
#print axioms force
#print axioms matched
#print axioms diff
#print axioms gram
#print axioms twoPlane
#print axioms cancelUnit
#print axioms spin
#print axioms endpoint
#print axioms addOffset
#print axioms branch
#print axioms volume
#print axioms squareRoot
#print axioms event
end Ledger
