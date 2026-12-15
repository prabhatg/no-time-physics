import Std
namespace Count
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
theorem varyingVacuum (dust rate shift : Int) (m : dust+rate=0)
    (b : dust+rate+shift=0) : shift=0 := by omega
theorem matchToday (matter A : Int) (h : A = 3*(1000-matter))
    (c : matter=315) : A = 2055 := by omega
theorem contrastDerivative (m h u v w f : Int) :
    -h*(u-2*f*w+v*f*f)-(m-h*f)*(v*f-w) =
    -h*u + h*f*w-m*v*f+m*w := by poly
theorem upperSplit (a b c d : Nat)
    (ha : a ≥ 42*42) (hb : b ≥ 149*149) (hc : c ≥ 371*371) (hd : d ≥ 106*106) :
    a+b+c+d > 168200 := by omega
theorem lowerSplit (s : Nat) (hs : s ≥ 416*416) : s > 168200 := by omega
theorem oneInput (q x A : Int) (p : q*x=(3-A)*x) (n : x ≠ 0) :
    q=3-A := Int.eq_of_mul_eq_mul_right n p
theorem innovation (x y : Int) :
    (x+y)*(x+y)+(x-y)*(x-y)=2*(x*x+y*y) := by poly
theorem cubicShell (x y : Int) :
    (x+y)*(x+y)*(x+y)=x*x*x+3*y*x*x+3*y*y*x+y*y*y := by poly
theorem blockVariance (n m : Int) :
    (n+m)*(n+m)-2*n*m=n*n+m*m := by poly
theorem contrastDefect (m h u w v f : Int) :
    (m*v-h*w)*f+h*u-m*w =
    h*(u-2*f*w+v*f*f)+(m-h*f)*(v*f-w) := by poly
theorem commonOffset (x y a : Int) : (x+a)-(y+a)=x-y := by omega
#print axioms cubicShell
#print axioms innovation
#print axioms contrastDerivative
#print axioms oneInput
end Count
