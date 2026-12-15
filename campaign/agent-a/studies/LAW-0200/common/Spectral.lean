import Std
namespace Unified

-- t=u(1-u). The scalar numerator is 1-4t, the Dirac numerator 8t.
theorem unique (b d : Int) :
    -4*b+8*d=0 ↔ b-2*d=0 := by omega

theorem kernel (b d t : Int) (h : b=2*d) :
    b*(1-4*t)+8*d*t=b := by
  rw [h,Int.mul_sub,Int.mul_one]
  rw [show 2*d*(4*t)=8*d*t by
    rw [Int.mul_assoc, ← Int.mul_assoc d 4 t, Int.mul_comm d 4]
    simp only [← Int.mul_assoc]
    rfl]
  omega

theorem crossing (s a : Int) :
    s-4-9*(s-4-4*a) = 4*(8+9*a-2*s) := by omega

#print axioms unique
#print axioms kernel
#print axioms crossing
end Unified
