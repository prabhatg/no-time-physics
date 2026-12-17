import Std
namespace Count
set_option maxHeartbeats 4000000
macro "poly167" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Cleared algebra only. Coefficients and common denominators chosen in the text.
theorem markVariance (p a b : Int) :
 p*(a*a+b)=p*a*a+p*b := by poly167
theorem markBias (n b a : Int) :
 n*(b+a)-n*b=n*a := by poly167
theorem countResidual (n m p : Int) :
 (n+p)-(m+p)=n-m := by omega
theorem conserved (d h r p : Int) (e : d+h*(r+p)=0) (f : r+p=0) :
 d=0 := by rw [f,Int.mul_zero] at e;omega
theorem exchange (r m g : Int) (h : r+m+g=0) : m+g= -r := by omega
theorem fourForm (t f z w : Int) :
 f*(f*w+t*z)=f*f*w+f*z*t := by poly167
theorem membrane (f q : Int) :
 f*f-(f-q)*(f-q)=f*q+f*q-q*q := by poly167
theorem translation (u v : Int) :
 (29*u+v)-(27*u+v)=2*u := by omega
theorem chargeSpan (i j k : Int) (h : i-j=2*k) :
 i=27*(14*j-k)+29*(k-13*j) ∧ j=(14*j-k)+(k-13*j) := by omega
theorem independentOffset (a b x r : Int)
 (h : -r ≤ a+x) (j : b+x ≤ r) : b-a ≤ 2*r := by omega
theorem signedClock (x y c : Int) :
 c*y-c*x=c*(y-x) := by rw [Int.mul_sub]
theorem bridge (x y m : Int) :
 (x+m)*(y+m)-x*y=m*(x+y+m) := by poly167
theorem reciprocalIncrement (x y a b c : Int)
 (hx : a*x=c) (hy : b*y=c) : (a-b)*x*y=c*(y-x) := by
 rw [Int.sub_mul,Int.sub_mul,hx,Int.mul_right_comm b x y,hy,Int.mul_sub]
theorem noClock (v p : Int) (hv : v>0) (h : v*p=0) : p=0 :=
 (Int.mul_eq_zero.mp h).resolve_left (Int.ne_of_gt hv)
theorem signedStationary (u v w : Int) (h : u<v) (j : w<v) :
 v-u>0 ∧ w-v<0 := by omega
theorem scale (a b c : Int) : a*(b*c)=(a*b)*c := by ac_rfl
theorem lens (s d h : Int) :
 (s+s)*(s+s)*(d*d+2*d*(s+s+d)-3*h*h) =
 16*d*s*s*s+12*s*s*(d*d-h*h) := by
 rw [show (16:Int)=((1+1)+(1+1)+(1+1)+(1+1)+(1+1)+(1+1)+(1+1)+(1+1)) by decide, show (12:Int)=((1+1)+(1+1)+(1+1)+(1+1)+(1+1)+(1+1)) by decide, show (3:Int)=1+1+1 by decide, show (2:Int)=1+1 by decide]
 simp only [Int.one_mul,Int.mul_one,Int.mul_assoc,Int.mul_add,Int.mul_sub,Int.add_mul,Int.sub_mul]
 all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
 all_goals omega
theorem mixed (g : Int) :
 (g*g+1)-(g+g)=(g-1)*(g-1) := by poly167
theorem response (v k q : Int) :
 (k*v)*(q*v)=(k*q)*(v*v) := by ac_rfl
theorem angleRatio (h x p a t r : Int)
 (ht : t+t=p*a*x) (hr : h*r=a) :
 t+t=p*(h*x)*r := by rw [ht,← hr]; ac_rfl
theorem shell (r s : Int) :
 (r+s)*(r+s)*(r+s)=r*r*r+(r*r*s+r*r*s+r*r*s)+(r*s*s+r*s*s+r*s*s)+s*s*s := by poly167
theorem quartic (a b c d : Int) :
 let p := fun i : Int => a+b*i+c*i*i+d*i*i*i
 p 0-4*p 1+6*p 2-4*p 3+p 4=0 := by
 dsimp
 simp only [Int.mul_zero,Int.mul_one,Int.zero_mul]
 omega
theorem qvLine (x k r q b : Int) (p : x>0)
 (h : r*x=k) (g : (q-b)*x=k*k) : q=k*r+b := by
 have e : ((q-b)-k*r)*x=0 := by rw [Int.sub_mul,g,Int.mul_assoc,h];omega
 have j := (Int.mul_eq_zero.mp e).resolve_right (Int.ne_of_gt p)
 omega
theorem qvSlope (k r s q w b : Int) (h : q=k*r+b) (j : w=k*s+b) :
 q-w=k*(r-s) := by rw [h,j,Int.mul_sub];omega
theorem uniqueAmplitude (k l r s : Int) (h : k*(r-s)=l*(r-s)) (j : r≠s) :
 k=l := by
 have p : (k-l)*(r-s)=0 := by rw [Int.sub_mul,h];omega
 rcases Int.mul_eq_zero.mp p with u|u <;> omega
theorem increments (a b c : Int) : (b-a)+(c-b)=c-a := by omega
theorem dustCancel (a b d : Int) (h : a+b=3*d) : a=3*d-b := by omega
theorem smoothResidual (x p v : Int) (h : v=3*(x-p)) : 3*x-v=3*p := by omega
theorem squareSlope (a b : Int) : (3*a-3*b)*(3*a-3*b)=9*((a-b)*(a-b)) := by
 rw [← Int.mul_sub, show (9:Int)=3*3 by decide]
 ac_rfl
theorem massWeight (a b u v : Int) (h : a>0) (j : b>0) (p : u>0) (q : v>0) :
 a*u+b*v>0 := Int.add_pos (Int.mul_pos h p) (Int.mul_pos j q)
#print axioms dustCancel
#print axioms smoothResidual
#print axioms squareSlope
#print axioms massWeight
#print axioms markVariance
#print axioms markBias
#print axioms countResidual
#print axioms conserved
#print axioms exchange
#print axioms fourForm
#print axioms membrane
#print axioms translation
#print axioms chargeSpan
#print axioms independentOffset
#print axioms signedClock
#print axioms bridge
#print axioms reciprocalIncrement
#print axioms noClock
#print axioms signedStationary
#print axioms scale
#print axioms lens
#print axioms mixed
#print axioms response
#print axioms angleRatio
#print axioms shell
#print axioms quartic
#print axioms qvLine
#print axioms qvSlope
#print axioms uniqueAmplitude
#print axioms increments
end Count
