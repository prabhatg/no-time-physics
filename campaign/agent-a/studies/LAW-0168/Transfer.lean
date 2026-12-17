import Std
namespace Transfer
set_option maxHeartbeats 4000000
macro "poly168" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Cleared integer polynomial certificates. Divide by the indicated positive scales in the text.
theorem gap (f e : Int) : f*f-(f-e)*(f-e)=f*e+f*e-e*e := by poly168
theorem bounce (r d s : Int) (h : d*r=s+s+s) :
 (s+s+s+s)*r*r*r-d*r*r*r*r=s*r*r*r := by rw [h]; poly168
theorem impedance (a b : Int) :
 (a+b)*(a+b)-(a-b)*(a-b)=(a+a+a+a)*b := by poly168
theorem impulse (a b : Int) :
 (a-b)*(a+b)=a*a-b*b := by poly168
theorem wallBalance (p t w q : Int) (h : w=t*(q-p)) : w+t*p=t*q := by rw [h]; poly168
theorem beam (z : Int) :
 (2+3*z)*(2+3*z)-(3*z)*(3*z)=4*(1+3*z) := by poly168
theorem energy (z : Int) :
 (2+3*z)*(2+3*z)-(1+3*z)=3*(1+3*z+3*z*z) := by poly168
theorem energyJump (z : Int) :
 3*(1+3*z+3*z*z)-(2+3*z)*(3*z)=3*(1+z) := by poly168
theorem momentumJump (z : Int) :
 (2+3*z)*(3*z)-((3*z)*(3*z)+(1+3*z))=3*z-1 := by poly168
theorem nullEntropy (z : Int) :
 (2+3*z-3*z)*(2+3*z-3*z)*(1+3*z) = 4*(1+3*z) := by poly168
theorem receiverStep (q r x : Int) : (q-x)+(r+x)=q+r := by omega
theorem redshift (q r x a b : Int) :
 b*(q+r)-(b*(q-x)+a*(r+x))=(b-a)*(r+x) := by poly168
theorem noPeak (a b c : Int) (h : a ≤ b) (k : b ≤ c) : a ≤ c ∧ ¬ (b>a ∧ b>c) := by omega
theorem pressure (r v : Int) : (r+v)+(r-3*v)=2*r-2*v := by omega
theorem enthalpy (r v : Int) : 3*(v+r)+(r-3*v)=4*r := by omega
theorem inj (r v : Int) : (r+v)-4*v=r-3*v := by omega
theorem adjoint (f g r p x y z w h j k : Int) :
 x*g+y*(r-j*f-h*g)+z*(-p)+w*(k*r)=
 (-j*y)*f+(x-h*y)*g+(y+k*w)*r-z*p := by poly168
theorem booleanCov (x y c : Int) :
 x*y*c-x*y=x*y*(c-1) := by poly168
theorem thinning (n b s : Int) :
 n*(b*s)*(b*s)=b*b*n*s*s := by poly168
theorem heatKernel (x y : Int) : x*(1-y)+x*y=x := by poly168
theorem packetTail (x y : Int) : x*x-y*y=(x-y)*(x+y) := by poly168
theorem scoreDelta (a n v d : Int) :
 (a+n)*(a+n)*v-a*a*(v+d)=(a+a+n)*n*v-a*a*d := by poly168
theorem nested (n m k : Int) (h : k=n) :
 n+m-2*k=m-n := by omega
theorem gaugeScale (a b c : Int) :
 (a*c)*(b*c)=a*b*(c*c) := by poly168
theorem lens (p l m : Int) :
 (l-p)*(m-p)=l*m-p*(l+m)+p*p := by poly168
theorem cusp (q v : Int) :
 q*(1+v*v)+(v+v)*(1-q)=v+v+q*(1-v)*(1-v) := by poly168
theorem shared (a b c : Int) : (a+c)-(b+c)=a-b := by omega
theorem records (r x y z : Int) : (r-(y-x))-(z-y)=r-(z-x) := by omega
#print axioms gap
#print axioms bounce
#print axioms impedance
#print axioms impulse
#print axioms wallBalance
#print axioms beam
#print axioms energy
#print axioms energyJump
#print axioms momentumJump
#print axioms nullEntropy
#print axioms receiverStep
#print axioms redshift
#print axioms noPeak
#print axioms pressure
#print axioms enthalpy
#print axioms inj
#print axioms adjoint
#print axioms booleanCov
#print axioms thinning
#print axioms heatKernel
#print axioms packetTail
#print axioms scoreDelta
#print axioms nested
#print axioms gaugeScale
#print axioms lens
#print axioms cusp
#print axioms shared
#print axioms records
end Transfer
