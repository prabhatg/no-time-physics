import Std
namespace Counts
set_option maxHeartbeats 4000000
macro "norm171" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Polynomial and order steps only. Integers after clearing units and denominators.
theorem exchange (x y j : Int) : (x+j)+(y-j)=x+y := by omega
theorem globalConst (p : Nat → Int) (h : ∀ i, p (i+1)=p i) (n : Nat) :
 p n=p 0 := by
 induction n with
 | zero => rfl
 | succ i ih => exact (h i).trans ih
theorem clockGauge (p h t u : Int) (e : p+h=0) :
 (p+h)*(t-u)=0 := by rw [e,Int.zero_mul]
theorem closedGrouping (x y a b : Int) :
 a*(x+y)+b*(x+y)*(x+y)-(a*x+b*x*x)-(a*y+b*y*y)=b*x*y+b*x*y := by norm171
theorem coherent (x y g : Int) : (x+y)*g=x*g+y*g := by norm171
theorem flux (e s : Int) : (e+e)*s+(e+e)*s=(1+1+1+1)*(e*s) := by norm171
theorem deltaN (v b : Int) (h : v=b+b) : v*b=b*b+b*b := by rw [h];norm171
theorem snapshot (x y : Int) : (x-y)*(x-y)=x*x+y*y-(x*y+y*x) := by norm171
theorem residual (c n m u v : Int) :
 (c*n+u)-(c*m+v)-c*(n-m)=u-v := by norm171
theorem boundedResidue (c n m u v : Int)
 (hu : 0≤u) (hv : 0≤v) (h : u<c) (k : v<c) :
 -c < (c*n+u)-(c*m+v)-c*(n-m) ∧ (c*n+u)-(c*m+v)-c*(n-m)<c := by
 rw [residual]; omega
theorem jumpGap (z r : Int) :
 z*(r+1)-((r-1)+(r-1))=(z-1-1)*r+z+1+1 := by norm171
-- coefficient of x^n/n! in (x-2) exp x+x+2 for n >= 2
theorem strictCoeff (n : Nat) (h : 3≤n) : (0:Int)<(n:Int)-2 := by omega
theorem positiveMixture (u v p q : Int)
 (hu : u>p+p) (hv : v>q+q) : u+v>(p+q)+(p+q) := by omega
theorem modularWitness (a b : Int) (h : a≠b) : a-b ≠ b-a := by omega
theorem compareAreas (n k : Int) :
 (n+k)*(n+k)-n*n=n*k+n*k+k*k := by norm171
theorem sphereTrace (a b c : Int) (h : a+b+c=0) (w : Int) :
 w*a+w*b+w*c=0 := by rw [← Int.mul_add,← Int.mul_add,h,Int.mul_zero]
theorem conservation (y z : Int) :
 y*((z-y*y)+(z-y*y))+y*((z-y*y)+(z-y*y))+
 y*(y*y+y*y+y*y+y*y-(z+z+z+z))=0 := by norm171
theorem riccati (y z : Int) :
 (z-y*y)+(z-y*y)+y*y+y*y=z+z := by omega
theorem tensorMatch (a b s c : Int) :
 (a*s+b*c)*(a*s+b*c)+(a*c-b*s)*(a*c-b*s)=(a*a+b*b)*(s*s+c*c) := by norm171
theorem softProj (u : Int) :
 (1-u)*(1+u)=1-u*u := by norm171
theorem spectralRatio (k q x t : Int) : (k*(4*q)*t)*(3*x)=(k*(12*q)*x)*t := by
 rw [show (12:Int)=3*4 by decide];norm171
theorem eliminate (a b c d e f : Int) (h : a=b*c) (j : d=b*e) :
 a*e*f=d*c*f := by rw [h,j];norm171
theorem edgeMaximum (x y : Int) :
 (x+y)*(x+y)-(x*y+x*y+x*y+x*y)=(x-y)*(x-y) := by norm171
theorem sumrule (p q r : Int) :
 (p-q)*(p-q)*r=(p*p+q*q)*r-(p*q*r+p*q*r) := by norm171
theorem tracefree (x y z : Int) : (x+y+z)*(x+y+z)-
 (x*x+y*y+z*z)=x*y+y*x+x*z+z*x+y*z+z*y := by norm171
theorem neutralPair (q x y : Int) :
 q*x+(-q)*y=q*(x-y) := by norm171
theorem independentRecords (x y a b : Int) :
 (x+a)-(y+b)=(x-y)+(a-b) := by omega
-- Recheck LAW-0170 mass and timelike steps with the present normalization.
theorem bilinearNat (g : Nat → Nat → Int)
 (h : ∀ i j k, g (i+j) k=g i k+g j k)
 (j : ∀ i k l, g i (k+l)=g i k+g i l) (x y : Nat) :
 g x y=(x:Int)*(y:Int)*g 1 1 := by
 have one : ∀ n : Nat, g 1 n=(n:Int)*g 1 1 := by
  intro n
  induction n with
  | zero =>
   have t:=j 1 0 0
   simp only [Nat.zero_add] at t
   change g 1 0 = (0:Int)*g 1 1
   rw [Int.zero_mul];omega
  | succ n ih => rw [j,ih];simp [Int.add_mul]
 induction x with
 | zero =>
  have t:=h 0 0 y
  simp only [Nat.zero_add] at t
  change g 0 y = (0:Int)*y*g 1 1
  rw [Int.zero_mul,Int.zero_mul];omega
 | succ n ih => rw [h,ih,one y];simp [Int.add_mul]
theorem massLaw (f : Nat → Int) (a b : Int) (zero : f 0=0)
 (step : ∀ n : Nat, f (n+1)=f n+a+b+b*n+b*n) (m : Nat) :
 f m=a*m+b*m*m := by
 induction m with
 | zero => change f 0=a*0+b*0*0; simp [zero]
 | succ n ih =>
  rw [step,ih]
  simp only [Int.natCast_add,Int.natCast_one]
  norm171
theorem ward (s q t k : Int) (p : 0<t) (a : 9*s*s*k*t≥q*q*q*q*t*t) :
 q*q*q*q*t ≤ 9*s*s*k := by
 exact Int.le_of_mul_le_mul_right a p
-- Score lower bound with dimensionless variance and area units cleared.
theorem scoreFloor (v w c : Int) (hw : 0<w) (hc : 85*w ≤ c)
 (h : c*c ≤ 37*w*v) : 195*w ≤ v := by
 have h0 : 0≤85*w := by omega
 have hx := Int.mul_le_mul_of_nonneg_left hc h0
 have hy := Int.mul_le_mul_of_nonneg_right hc (Int.le_trans h0 hc)
 have hz : (85*w)*(85*w) ≤ 37*w*v := Int.le_trans hx (Int.le_trans hy h)
 have ht : 7225*(w*w) ≤ 37*(v*w) := by
  rw [show (7225:Int)=85*85 by decide]
  simpa only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm] using hz
 apply Int.le_of_mul_le_mul_right _ hw
 rw [Int.mul_assoc]; have hh := Int.mul_nonneg (Int.le_of_lt hw) (Int.le_of_lt hw)
 omega
theorem linearRecord (c f u : Int) : c*(f+u)-c*f=c*u := by norm171
theorem bulkRatio (q x r : Int) (h : q*x=3*r) :
 (q+q+q+q)*x=12*r := by
 rw [Int.add_mul,Int.add_mul,Int.add_mul,h];omega
#print axioms exchange
#print axioms globalConst
#print axioms clockGauge
#print axioms closedGrouping
#print axioms coherent
#print axioms flux
#print axioms deltaN
#print axioms snapshot
#print axioms residual
#print axioms boundedResidue
#print axioms jumpGap
#print axioms strictCoeff
#print axioms positiveMixture
#print axioms modularWitness
#print axioms compareAreas
#print axioms sphereTrace
#print axioms conservation
#print axioms riccati
#print axioms tensorMatch
#print axioms softProj
#print axioms spectralRatio
#print axioms eliminate
#print axioms edgeMaximum
#print axioms sumrule
#print axioms tracefree
#print axioms neutralPair
#print axioms independentRecords
#print axioms bilinearNat
#print axioms massLaw
#print axioms ward
#print axioms scoreFloor
#print axioms linearRecord
#print axioms bulkRatio
end Counts
