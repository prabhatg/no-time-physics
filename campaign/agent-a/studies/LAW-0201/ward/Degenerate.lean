import Std
namespace Degenerate

theorem hyper (f : Int) :
    2*f + 2*f - 4*f = 0 := by omega

theorem vector (f : Int) :
    (2*f+2*f) - (2*f+2*f) = 0 := by omega

theorem massPair (m n : Int) :
    (4*m*m - 4*n*n) = 4*(m-n)*(m+n) := by
  simp only [Int.mul_add,Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem quartic (m n : Int) :
    (4*(m*m)*(m*m) - 4*(n*n)*(n*n)) = 4*(m*m-n*n)*(m*m+n*n) := massPair (m*m) (n*n)

-- Mixed and holomorphic inverse scalar kernels, unit hyper mass.
theorem scalar (t b z : Int) :
  (4*t-4*b) + (-4*t+(4+2*z)*b) = 2*z*b ∧ (-2*b+2*b=0) := by
  rw [Int.add_mul]
  constructor <;> omega

theorem split (u x y : Int) :
  2*(1-2*u)*(1-2*u)*x + 8*u*(1-u)*y - 2*x = 8*u*(1-u)*(y-x) := by
  have h : 2*(1-2*u)*(1-2*u)+8*u*(1-u)=2 := by
    simp only [Int.mul_sub,Int.sub_mul,Int.mul_one,Int.one_mul,← Int.mul_assoc]
    simp only [show (2:Int)*2 = 4 by decide, show (4:Int)*u*2 = 8*u by rw [Int.mul_assoc,Int.mul_comm u 2, ← Int.mul_assoc];rfl]
    omega
  rw [show 2*(1-2*u)*(1-2*u)=2-8*u*(1-u) by omega]
  rw [Int.sub_mul, Int.mul_sub _ y x]
  omega

#print axioms hyper
#print axioms vector
#print axioms massPair
#print axioms quartic
#print axioms scalar
#print axioms split
end Degenerate
