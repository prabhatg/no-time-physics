import Std
namespace Waves
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
-- Integer polynomial identities, with numerical factors cleared.
-- Local variance and constraint elimination, cleared integer coefficients.
theorem variance4 (a b c d : Int) :
    4*(a*a+b*b+c*c+d*d)-(a+b+c+d)*(a+b+c+d)=
    (a-b)*(a-b)+(a-c)*(a-c)+(a-d)*(a-d)+
    (b-c)*(b-c)+(b-d)*(b-d)+(c-d)*(c-d) := by poly
theorem elim (a b c d u : Int) :
    4*((a-u)*(a-u)+(b-u)*(b-u)+(c-u)*(c-u)+(d-u)*(d-u))=
    4*(a*a+b*b+c*c+d*d)-(a+b+c+d)*(a+b+c+d)+
    (4*u-a-b-c-d)*(4*u-a-b-c-d) := by poly
theorem shifted (x y r : Int) : (x+r)-(y+r)=x-y := by omega
theorem sumClosed (a b c d : Int) : a-b+(b-c)+(c-d)+(d-a)=0 := by omega
theorem edge (a b c d : Int) :
 (2*a-b-d)+(2*b-a-c)+(2*c-b-d)+(2*d-a-c)=0 := by omega
theorem ring (a b c d : Int) :
    a*(2*a-b-d)+b*(2*b-a-c)+c*(2*c-b-d)+d*(2*d-a-c)=
    (a-b)*(a-b)+(b-c)*(b-c)+(c-d)*(c-d)+(d-a)*(d-a) := by poly
theorem L2 (a b : Int) : 2*a-b-(-b)=2*a := by omega
theorem L4 (x : Int) : 2*x-(-x)-(-x)=4*x := by omega
theorem kinetic (x y z : Int) : x*(y-z)+z*x=x*y := by poly
theorem inertial (n j : Int) : 4*n*j*j=4*j*(n*j) := by poly
theorem response (s x : Int) :
    s*(4-x)*(16-x)-x*(4-2*s)*(16-x)-x*s*(4-x)=
    4*(x*x-(16-2*s)*x+16*s) := by poly
theorem acoustic (x s : Int) (h : x*x-(16-2*s)*x+16*s=0) :
    16*(x-s)=x*(x+2*s) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_add, Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] at *
  omega
theorem complexPole (a b w : Int) (pos : 0<a) (nonneg : 0≤w)
 (im : 2*a*b=0) : a*a-b*b+w>0 := by
  have h : b=0 := (Int.mul_eq_zero.mp im).resolve_left (by omega)
  rw [h,Int.mul_zero,Int.sub_zero]
  have := Int.mul_pos pos pos
  omega
theorem sq (a : Int) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
theorem noNeg (a b : Int) : 0 ≤ a*a+b*b :=
  Int.add_nonneg (sq a) (sq b)
theorem transfer (x p v f : Int) (q : v=p) (s : f= -x) : x*v+p*f=0 := by
  rw [q,s]; poly
theorem kick (p j : Int) : (p+j)*(p+j)-p*p=j*j+2*p*j := by poly
theorem inverse (x s : Int) (circ : x*x+s*s=1) :
    (x-1)*(x-1)+s*s=2*(1-x) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.one_mul,Int.mul_one]
  omega
theorem sumWork (a b c d e f : Int) (p : a=b-c) (q : d=e-f) :
    a+d=b+e-(c+f) := by omega
theorem conjugate (w m x : Int) : 2*w*m*(1-x)=2*w*m-2*w*m*x := by poly
theorem balance (field battery recoil cost : Int) (e : field+battery+recoil=0) :
    cost*field+cost*battery+cost*recoil=0 := by
  rw [←Int.mul_add,←Int.mul_add,e,Int.mul_zero]
theorem gradient (a b : Int) : (a-b)+(b-a)=0 := by omega
theorem origin (a t : Int) (zero : a+t=0) : t= -a := by omega
theorem moving (x y j : Int) (stationary : x+j=x) : y-j=y := by omega
theorem neutral (a b : Int) : (a+b)-(b+a)=0 := by omega
theorem weight (a b : Int) : (a+b)*(a+b)+(a-b)*(a-b)=2*(a*a+b*b) := by poly
theorem compact (k : Int) : (k+1)*(k+2)-k*(k+1)=2*(k+1) := by poly
theorem addLimit (u v w : Int) (a : u≤v) (b : v<w) : u<w := by omega
theorem countLoss (n x : Int) (m : 4*x=3*n) : 4*(n-x)=n := by omega
#print axioms variance4
#print axioms elim
#print axioms shifted
#print axioms sumClosed
#print axioms edge
#print axioms ring
#print axioms L2
#print axioms L4
#print axioms kinetic
#print axioms inertial
#print axioms response
#print axioms acoustic
#print axioms complexPole
#print axioms sq
#print axioms noNeg
#print axioms transfer
#print axioms kick
#print axioms inverse
#print axioms sumWork
#print axioms conjugate
#print axioms balance
#print axioms gradient
#print axioms origin
#print axioms moving
#print axioms neutral
#print axioms weight
#print axioms compact
#print axioms addLimit
#print axioms countLoss
end Waves
