import Std
namespace Bound
theorem transport (a b c d : Int) (h : 2*a+b=2*c+d) : b-d=2*(c-a) := by omega
theorem screened (a b c : Int) (h : a>b) (p : c>0) : c*a>c*b :=
 Int.mul_lt_mul_of_pos_left h p
theorem divergent (k l m : Int) (p : k>0) (h : l>m) :
 k*l-k*m>0 := by have := screened l m k h p; omega
theorem ambiguity (s a b : Int) (h : s≠0) (p : a≠b) :
    a*s≠b*s := by
  intro he
  have z : (a-b)*s=0 := by rw [Int.sub_mul,he];omega
  rcases Int.mul_eq_zero.mp z with c|c <;> omega
#print axioms transport
#print axioms screened
#print axioms divergent
#print axioms ambiguity
end Bound
