import Std
namespace Blocks
-- Operations on cleared integer coefficients of the Laurent expansion.
theorem equiv (a b c d : Int) (h : a+b=c+d) : c-a=b-d := by omega
theorem trace (a b k c d : Int) (hn : a≠b) (h : c≠d)
    (p : a*(c-d)=k) (q : b*(c-d)=k) : False := by
  have z : (a-b)*(c-d)=0 := by rw [Int.sub_mul,p,q]; omega
  rcases Int.mul_eq_zero.mp z with e | e <;> omega
theorem unique (d w t r k l : Int) (hd : d≠0)
    (p : w+d*k=t+r) (q : w+d*l=t+r) : k=l := by
  have y : d*k=d*l := by omega
  have z : d*(k-l)=0 := by rw [Int.mul_sub,y]; omega
  rcases Int.mul_eq_zero.mp z with e | e <;> omega
theorem shift (a b c : Int) (h : a=b) : a+c=b+c := by rw [h]
#print axioms equiv
#print axioms trace
#print axioms unique
#print axioms shift
end Blocks
