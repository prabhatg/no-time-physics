import Std
namespace Volume

-- The one-site increment per direction has a linear coefficient of three.
theorem dilation (h : Int) : (1+h)*(1+h)*(1+h) =
    1+(h+h+h)+(h*h+h*h+h*h)+h*h*h := by
  simp only [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_one]
  omega

def lapse (sites density : Int) := sites*density
def scale (sites density : Int) := sites*(density+density+density)
theorem ratio (sites density : Int) :
    scale sites density = 3*lapse sites density := by
  unfold scale lapse
  rw [Int.mul_add, Int.mul_add]
  omega

theorem cancellation (sites density : Int) :
    lapse sites density+lapse sites (-density)=0 ∧
    scale sites density+scale sites (-density)=0 := by
  rw [ratio,ratio]
  simp only [lapse, Int.mul_neg]
  omega

theorem defect (m n : Int) (c : n=m*(m+1)) :
    9*n-(2*m+1)*(2*m+1) = 5*n-1 := by
  rw [c]
  simp only [Int.add_mul,Int.mul_add,Int.one_mul,Int.mul_one,Int.mul_assoc]
  rw [show m*(2*m) = 2*(m*m) by rw [←Int.mul_assoc,Int.mul_comm m 2,Int.mul_assoc]]
  omega

theorem loss (n d : Int) (h : n ≥ 2) (k : 9*d = 5*n-1) : 2*d ≥ n := by omega
theorem tail (c first remainder : Int) (a : 4*first ≥ c)
    (b : 8*remainder ≥ -c) : 8*(first+remainder) ≥ c := by omega
#print axioms dilation
#print axioms ratio
#print axioms cancellation
#print axioms defect
#print axioms tail
end Volume
