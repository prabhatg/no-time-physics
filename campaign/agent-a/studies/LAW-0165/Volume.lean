import Std
namespace Volume
set_option maxHeartbeats 4000000
macro "poly165" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Polynomial identities on cleared integer quantities in the homogeneous sector.
theorem shift (u l c : Int) : (u+c)+(l-c)=u+l := by omega
theorem fixedSector (u l c : Int) (h : (u+c)+l=u+l) : c=0 := by omega
theorem potentialJet (u c s k x : Int) :
  ((u+c)+s*x+k*x*x)-(u+c)=(u+s*x+k*x*x)-u := by omega
theorem illegal (l c d : Int) (h : l-c=l-d) : c=d := by omega
theorem flux (v z u l c : Int) :
  -(v*((u+c)+(l-c)))+(l-c)*z = -(v*(u+l))+l*z-c*z := by
  rw [shift,Int.sub_mul]; omega
theorem projected (u a c : Int) : (u+c)-(a+c)=u-a := by omega
theorem contrast (u v a : Int) : (u-a)-(v-a)=u-v := by omega
theorem trace (t c : Int) : 4*(t-c)=4*t-4*c := by omega
theorem scale (v c : Int) : v*(c+c)=v*c+v*c := by rw [Int.mul_add]
theorem momentum (l t a b : Int) : (l*t+a+b)-l*t=a+b := by omega
theorem lapse (n v : Int) (a : n>0) (b : v>0) : n*v>0 := Int.mul_pos a b
theorem divide (v p h : Int) (a : v≠0) (b : v*(p+h)=0) : h= -p := by
  have u := (Int.mul_eq_zero.mp b).resolve_left a
  omega
theorem kinetic (px2 v2 pv2 p2 B : Int)
  (h : 2*px2=3*v2*pv2) :
  2*(-px2+p2+2*v2*B)= -3*v2*pv2+2*p2+4*v2*B := by
  rw [Int.neg_mul,Int.neg_mul,Int.mul_assoc 3,Int.mul_assoc 4]
  rw [Int.mul_assoc 3] at h
  rw [Int.mul_assoc 2 v2]
  omega
theorem eigenSign (lambda e : Int) (h : lambda+e=0) : -lambda=e := by omega
theorem phaseGap (l m c : Int) : (l-c)-(m-c)=l-m := by omega
theorem robin (r x y : Int) : x*(r*y)-(r*x)*y=0 := by
  rw [Int.mul_left_comm,Int.mul_assoc,Int.sub_self]
theorem thermo (w p t : Int) (h : p=w*t) : p*p=w*w*(t*t) := by
  rw [h]; ac_rfl
theorem survival (x y n : Int) : (x+n)-(y+n)=x-y := by omega
theorem aligned (c p : Int) (h : 3*p=8*c) (k : c=0) : p=0 := by omega
theorem common (x h : Int) (a : x-24*h=0) (b : x=0) : h=0 := by omega
theorem torque (p q h j : Int) (e : p-q= -h*j) : p=q-h*j := by
  rw [Int.neg_mul] at e
  omega
theorem angleDifference (b1 b2 c : Int) : (b1+c)-(b2+c)=b1-b2 := by omega
theorem tomography (g u v : Int) :
    (g*u)*(g*u)*(v*v)=(g*v)*(g*v)*(u*u) := by ac_rfl
theorem equalAngles (s c t : Int) : (s*c+t)+(s*c-t)=2*(s*c) := by omega
theorem oscillator (a b c d : Int) :
  (a*c+b*d)*(a*c+b*d)+(a*d-b*c)*(a*d-b*c)=(a*a+b*b)*(c*c+d*d) := by poly165
theorem conserved (v c t : Int) : (v*c)*t=(v*t)*c := by ac_rfl
theorem cycle : 720*719=719*720 ∧ (720:Int)-719=1 := by decide
#print axioms shift
#print axioms fixedSector
#print axioms potentialJet
#print axioms illegal
#print axioms flux
#print axioms projected
#print axioms contrast
#print axioms trace
#print axioms scale
#print axioms momentum
#print axioms lapse
#print axioms divide
#print axioms kinetic
#print axioms eigenSign
#print axioms phaseGap
#print axioms robin
#print axioms thermo
#print axioms survival
#print axioms aligned
#print axioms common
#print axioms torque
#print axioms angleDifference
#print axioms tomography
#print axioms equalAngles
#print axioms oscillator
#print axioms conserved
#print axioms cycle
end Volume
