import Std
namespace Gauge
set_option maxHeartbeats 4000000

-- Rational coefficients after clearing denominators. Scalars can represent individual entries.
theorem oddProjection (v : Int) (h : v= -v) : v=0 := by omega
theorem split (a b s t : Int) (p : a=s+t) (q : b=s-t) :
    a+b=2*s ∧ a-b=2*t := by omega
theorem metric (p q g : Int) (h : 3*p= -3*q-g) : 3*(p+q)= -g := by omega
theorem radial (g z dg : Int) (u : 3*z= -3*dg-g) (v : 3*dg= -2*g) :
    3*z=g := by omega
theorem sixLegs (norm d1 d2 d3 : Int)
    (a : 3*d1= -norm) (b : 3*d2= -norm) (c : 3*d3= -norm) :
    norm+d1+d2+d3=0 := by omega
theorem logSlope (a b n d : Int) (p : a=n+3*b) (q : d=3*b+n) : a=d := by omega
theorem inverse (u v : Int) : u*(-v)+v*u=0 := by
  simp only [Int.mul_neg,Int.mul_comm];omega
theorem shapeCancellation (x y : Int) : x*(2*y)-2*(x*y)=0 := by
  rw [Int.mul_left_comm];omega
theorem stationary (u v : Int) (p : u*v=0) (q : u≠0) : v=0 :=
  (Int.mul_eq_zero.mp p).resolve_left q
theorem signChange (a b c d : Int) (p : a<0) (q : b>0) (r : c>0) (s : d>0) :
    a*b<0 ∧ c*d>0 := ⟨Int.mul_neg_of_neg_of_pos p q,Int.mul_pos r s⟩
theorem crossing (x : Int) : (x-1)*(x-1)-3=x*x-2*x-2 := by
  simp only [Int.sub_mul,Int.mul_sub,Int.one_mul,Int.mul_one];omega
theorem thresholdTest (a b : Int) (p : 16807*a= -297*b) (q : 0<b) : a<0 := by omega
theorem ratioTest (a b : Int) (p : 455*a= -162*b) (q : 0<b) : a≠0 := by omega
theorem chargeCalibration (x y : Int) (p : 2*x+y=108) (q : 8*x-5*y= -108) :
    x=24 ∧ y=60 := by omega
theorem mimic (a b : Int) (h : a= -b) : a*a=b*b := by rw [h,Int.neg_mul_neg]
theorem lostSign (a b : Int) (h : a*a=b*b) :
    a=b ∨ a= -b := by
  have p : (a-b)*(a+b)=0 := by
    simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_comm] at *
    omega
  rcases Int.mul_eq_zero.mp p with x|x <;> omega

#print axioms oddProjection
#print axioms split
#print axioms metric
#print axioms radial
#print axioms sixLegs
#print axioms logSlope
#print axioms inverse
#print axioms shapeCancellation
#print axioms stationary
#print axioms signChange
#print axioms crossing
#print axioms thresholdTest
#print axioms ratioTest
#print axioms chargeCalibration
#print axioms mimic
#print axioms lostSign
end Gauge
