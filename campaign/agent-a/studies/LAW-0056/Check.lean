import Std

namespace Boundary
def V (x h : Int) := x*x + 2*x*h

theorem fair (x : Int) :
    (x+1)*(x+1)+(x-1)*(x-1) = 2*(x*x)+2 := by
  simp [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  omega

theorem forward (x : Int) :
    3*V (x+1) 1+V (x-1) (-1) = 4*V x 1+12 := by
  simp [V,Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  omega

theorem backward (x : Int) :
    3*V (x-1) (-1)+V (x+1) 1 = 4*V x (-1)+12 := by
  simp [V,Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  omega

theorem ends (m : Int) :
    V m 1=m*m+2*m ∧ V (-m) (-1)=m*m+2*m := by
  simp [V]

theorem ordinary (m : Int) : 4*(m*m)=(2*m)*(2*m) := by
  rw [Int.mul_assoc, ← Int.mul_assoc m 2 m, Int.mul_comm m 2,
      Int.mul_assoc 2 m m, ← Int.mul_assoc 2 2 (m*m)]
  rfl

theorem atEight (m : Int) (h : m=4) : 2*(m*m+2*m)=48 ∧ 4*(m*m)=64 := by
  subst m
  decide

-- In the ideal family, let a and b be the means at 6 and 8, scaled by a denominator d.
theorem transfer (a b p d : Int) (h : a=24*(d+p)) (k : b=32*(d+2*p)) :
    3*b=8*a-96*d := by omega

theorem zeroTrap (a b : Int) (h : a=b) : (a-b-2)*(a-b-2)-4=0 := by
  rw [h,Int.sub_self]
  decide
end Boundary
