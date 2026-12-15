import Std
namespace Edge
set_option maxHeartbeats 4000000
macro "norm176" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
def divergence (l : List (Int × Int)) : Int :=
  (l.map (fun z => z.1+z.2)).sum
theorem closure (l : List Int) : divergence (l.map (fun n => (n,-n)))=0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [divergence,List.map_cons,List.sum_cons] at *
    omega
theorem divergenceTriangle (x y z : Int) : x-z+(y-x)+(z-y)=0 := by omega
theorem invisible (x y z k : Int) :
 (x+k)-(z+k)=x-z ∧ (y+k)-(x+k)=y-x ∧ (z+k)-(y+k)=z-y := by omega
theorem kernel (x y z a b c : Int) (p : x-z=a-c) (q : y-x=b-a) :
 ∃ k : Int, x=a+k ∧ y=b+k ∧ z=c+k := by
  exact ⟨x-a,by omega,by omega,by omega⟩
theorem gauge (s i j t x y z w : Int) :
 (x+i-s)+(y+t-i)-(z+j-s)-(w+t-j)=x+y-z-w := by omega
theorem triangleTree (a b c : Int) :
 (a+b)*(b+c)-b*b=a*b+a*c+b*c := by norm176
theorem factorReflection (a b c d : Int) :
 (a*c-b*d)*(a*c-b*d)+(a*d+b*c)*(a*d+b*c)=
 (a*c+b*d)*(a*c+b*d)+(b*c-a*d)*(b*c-a*d) := by norm176
theorem scaledGap (s m : Int) (h : 0 ≤ s) (j : 0 < m) :
 6*m ≤ 2*m+12*s-(-4*m) ∧ 0 < 2*m+12*s-(-4*m) := by omega
theorem contact (m v : Int) : 2*m-6*v = -4*m ↔ v=m := by omega
theorem crossingIncidence (a b x y : Int) :
 a*x-a*y+b*y-b*x=(a-b)*(x-y) := by norm176
#print axioms closure
#print axioms divergenceTriangle
#print axioms invisible
#print axioms kernel
#print axioms gauge
#print axioms triangleTree
#print axioms factorReflection
#print axioms scaledGap
#print axioms contact
#print axioms crossingIncidence
end Edge
