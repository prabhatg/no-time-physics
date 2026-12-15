import Std
namespace OneCount
set_option maxHeartbeats 4000000
macro "norm169" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Cleared scalar polynomial identities over integers.
theorem compensate (n m : Int) : (n-m)+m=n := by omega
theorem addVolume (x y v w : Int) : x+y-(v+w)=(x-v)+(y-w) := by omega
theorem clockDensity (n v m : Int) : n-m*v=m*(n-v)+n-m*n := by norm169
theorem additiveCount (f : Nat → Int) (h : ∀ a b, f (a+b)=f a+f b) (n : Nat) :
 f n = (n:Int)*f 1 := by
 induction n with
 | zero => have t:=h 0 0; simp only [Nat.zero_add] at t; change f 0 = (0:Int)*f 1; rw [Int.zero_mul]; omega
 | succ n ih => rw [h,ih];simp [Int.add_mul]
theorem noDrift (n m : Int) (h : n*m=0) (p : 0<m) : n=0 :=
 (Int.mul_eq_zero.mp h).resolve_right (Int.ne_of_gt p)
theorem sameReadout (n v m : Int) (h : n=m*v) : n-m*v=0 := by omega
theorem swap (p f : Int) : (p-f)+(f-p)=0 := by omega
theorem parity (p f : Int) : p+f-(p-f)=2*f := by omega
theorem signedVariance (p f : Int) : (p-f)*(p-f)+(p+f)*(p+f)=p*p+p*p+f*f+f*f := by norm169
theorem conditionalZero (p f d : Int) : d*(p-f)+d*(f-p)=0 := by norm169
theorem mixedClock (p f : Int) : (p+f)*(p-f)=p*p-f*f := by norm169
theorem poissonAdd (x y m n : Int) :
 (x+y)*(x+y)-(m+n)*(m+n)=(x*x-m*m)+(y*y-n*n)+(x*y-m*n)+(x*y-m*n) := by norm169
theorem release (x y : Int) (h : x≥0) (k : y≥0) (t : x+y=0) : x=0 ∧ y=0 := by omega
theorem chainOffset (r a b : Int) : (r*a-b)-r*(a-b)=b*(r-1) := by norm169
theorem lens (l p : Int) :
 (3*l*l-(l+l+l+l)*p+p*p)=(l-p)*(l+l+l-p) := by
 have t : 3*l*l=(l+l+l)*l := by rw [show (3:Int)=1+1+1 by decide]; norm169
 rw [t];norm169
theorem pooled (p f d : Int) : (2*(p+f)+d)-2*(p+f)=d := by omega
theorem rulerVar (a b x y : Int) :
 b*(x+y)*(x+y)+b*(x+y)*(x+y)+(a-b)*x*x =
 (a+b)*x*x+(b+b+b+b)*x*y+(b+b)*y*y := by norm169
theorem logGrad (a b r g : Int) (h : b=a*r) :
 (1-g*r)*a+g*b=a := by rw [h];norm169
theorem geodesic (a b c : Int) :
 (a+b)*(a+b)+a*b*(c-1)+a*b*(c-1)=a*a+b*b+a*b*c+a*b*c := by norm169
theorem fresh (a b t : Int) (i : t < 2*a) (j : t < 2*b) : t<a+b := by omega
theorem stepCov (x y z : Int) (h : x*z=0) : (x-y)*z= -(y*z) := by rw [Int.sub_mul,h];omega
theorem composition (x y : Int) :
 (x+y)*(x+y)+(x-y)*(x-y)=x*x+x*x+y*y+y*y := by norm169
theorem excess (x y : Int) (h : x*x+y*y>0) : 0<x*x+x*x+y*y+y*y := by omega
theorem velocity (g m h k : Int) (e : g*h*m*m=3*k) : 2*(g*h*m*m)=6*k := by omega
theorem twoAxes (g x : Int) (h : 3*x=2*g) : 3*(x+x)=4*g := by omega
theorem screening (s r p : Int) (h : r=s-p) : r+p=s := by omega
theorem reset (x y v : Int) : (x+v)-(y+v)=x-y := by omega
theorem heater (v r : Int) : 3*(v+r)+r-3*v=4*r := by omega
theorem clockNoise (x y z : Int) :
 (x+y-z-z)*(x+y-z-z)=(x+y)*(x+y)-(x+y)*(z+z)-(x+y)*(z+z)+(z+z)*(z+z) := by norm169
-- Arbitrary number of covariance entries, on one common rational denominator.
theorem covarianceSum (entries : List Int) (k : Int) (bound : ∀ x ∈ entries, x ≤ k) :
 entries.sum ≤ entries.length * k := by
 induction entries with
 | nil => simp
 | cons h t ih =>
   have hb := bound h (by simp)
   have ht := ih (fun x hx => bound x (by simp [hx]))
   simp only [List.sum_cons,List.length_cons,Int.natCast_add,Int.natCast_one,Int.add_mul,Int.one_mul]
   omega
theorem compositeConflict (entries : List Int) (k a target : Int)
 (size : (entries.length : Int) = a*a) (bound : ∀ x ∈ entries, x ≤ k)
 (gap : a*a*k < target) : entries.sum ≠ target := by
 have h := covarianceSum entries k bound
 rw [size] at h
 omega
theorem cubeBound (x y : Int) (ha : 0 ≤ x) (hb : x ≤ y) :
 x*x*x ≤ y*y*y := by
 have hy := Int.le_trans ha hb
 have h2 := Int.mul_le_mul hb hb ha hy
 exact Int.mul_le_mul h2 hb ha (Int.mul_nonneg hy hy)
theorem scaleElimination (k r v m c : Int)
 (h : k*k*k*(m*m) = c) (g : r*r*v=m) :
 k*k*k*(r*r*r*r)*(v*v)=c := by
 rw [← h, ← g]
 ac_rfl
theorem noSignedHeater (gain past future : Int) (h : 0 < gain)
 (a : past = gain) (b : future = gain) : past + future ≠ 0 := by omega
#print axioms compensate
#print axioms addVolume
#print axioms clockDensity
#print axioms additiveCount
#print axioms noDrift
#print axioms sameReadout
#print axioms swap
#print axioms parity
#print axioms signedVariance
#print axioms conditionalZero
#print axioms mixedClock
#print axioms poissonAdd
#print axioms release
#print axioms chainOffset
#print axioms lens
#print axioms pooled
#print axioms rulerVar
#print axioms logGrad
#print axioms geodesic
#print axioms fresh
#print axioms stepCov
#print axioms composition
#print axioms excess
#print axioms velocity
#print axioms twoAxes
#print axioms screening
#print axioms reset
#print axioms heater
#print axioms clockNoise
#print axioms covarianceSum
#print axioms compositeConflict
#print axioms cubeBound
#print axioms scaleElimination
#print axioms noSignedHeater
end OneCount
