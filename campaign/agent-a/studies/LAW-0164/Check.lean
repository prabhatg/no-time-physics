import Std
namespace Joint
set_option maxHeartbeats 4000000
macro "poly164" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
theorem calibration (a m c y : Int) (h : 13400*m=9*a)
    (j : 100*c= -878*a+100*m) (k : 100*y= -695*a) :
    93130*c=117643*y := by omega
theorem step (u t i j k : Int) (h : 5*i=5*u+2*t)
    (h2 : j=u) (h3 : k=u+t) :
    5*i+3*j=8*u+2*t ∧ k-u=t := by omega
theorem cancel (u t : Int) (h : u+t=0) : 8*u+2*t=6*u := by omega
theorem zeroLinear (b : Int) (h : 2*b=2*18-36) : b=0 := by omega
theorem strong (u t : Int) : 4*(u+t)=(4*u+t)+3*t := by omega
theorem beta : 3*18-2*6=42 ∧ 3*6=18 ∧ 42-18=24 := by decide
theorem energy (v b c d : Int) :
    v*v*(b*(c-d))=(v*b)*(v*c-v*d) := by poly164
theorem normalized (v e b c d : Int)
    (h : e*(2+b*(c+d))=2*(b*(c-d))) :
    e*(2*(v*v)+(v*b)*(v*c+v*d))=2*((v*b)*(v*c-v*d)) := by
  calc
    _ = v*v*(e*(2+b*(c+d))) := by poly164
    _ = v*v*(2*(b*(c-d))) := by rw [h]
    _ = _ := by poly164
theorem gram (k x t : Int) :
    (k+(x+t)*(x+t))*(k+x*x)-(k+x*(x+t))*(k+x*(x+t))=k*t*t := by poly164
theorem contrast (k x t : Int) :
    k+(x+t)*(x+t)-(k+x*(x+t))-(k+x*(x+t))+(k+x*x)=t*t := by poly164
theorem joint (k d f g t : Int) (h : d*f=t*t) (j : d*d*g=k*t*t) :
    d*d*(k*f*f)=d*d*(t*t*g) := by
  calc
    _ = k*(d*f)*(d*f) := by poly164
    _ = (k*t*t)*(t*t) := by rw [h]; poly164
    _ = _ := by rw [←j]; poly164
theorem arbitrary (g a b s t k : Int)
    (h : (s-g)*(g+a)=k) (j : (t-g)*(g+b)=k) :
    (s-t-a+b)*g=t*b-s*a := by
  have r : (s-t-a+b)*g-(t*b-s*a)=(s-g)*(g+a)-(t-g)*(g+b) := by poly164
  rw [h,j] at r
  omega
theorem isospin (x y : Int) (h : x=y) :
    17*(1-2*x)=17*(1-2*y) := by omega
theorem mixture (g h d l a x y z q r : Int) :
    (g+h*x+d*y+l*z+a*q)-(g+h*x+d*y+l*z+a*r)=a*(q-r) := by rw [Int.mul_sub]; omega
theorem pole : 18-4*(4:Int)=2 := by decide
theorem split (m s : Int) : (m+s)*(m+s)-m*m=2*m*s+s*s := by
  rw [Int.mul_assoc (2:Int), show 2*(m*s)=m*s+m*s by omega]
  poly164
theorem threshold (p u t d g : Int)
    (h : 3*137*d= -(8*u+2*t)) (j : 9*g= -(2*p*(u+t))) :
    3*(4*u+t)*g=137*p*(u+t)*d := by
  have m : (8*u+2*t)*(9*g)=(3*137*d)*(2*p*(u+t)) := by
    rw [j]
    rw [h,Int.neg_mul,Int.mul_neg]
  rw [show 8*u+2*t=2*(4*u+t) by omega, show 9*g=3*3*g by omega] at m
  have e : (2*3)*(3*(4*u+t)*g)=(2*3)*(137*p*(u+t)*d) := by
    calc
      _ = 2*(4*u+t)*(3*3*g) := by ac_rfl
      _ = _ := m
      _ = _ := by ac_rfl
  omega
#print axioms calibration
#print axioms step
#print axioms cancel
#print axioms zeroLinear
#print axioms strong
#print axioms beta
#print axioms energy
#print axioms normalized
#print axioms gram
#print axioms contrast
#print axioms joint
#print axioms arbitrary
#print axioms isospin
#print axioms mixture
#print axioms pole
#print axioms split
#print axioms threshold
end Joint
