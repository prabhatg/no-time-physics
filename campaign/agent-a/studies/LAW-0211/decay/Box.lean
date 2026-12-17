import Std
namespace Box
theorem ward (q l e h : Int) : q*(e+h*l)-(q*h)*l=q*e := by
  simp only [Int.mul_add,Int.mul_assoc,Int.add_sub_cancel]
theorem restored (x y z : Int) : (x*y*z)*y*(x*z)=(x*y*z)*(x*y*z) := by
  ac_rfl
theorem null (a b c : Int) : a*0+b*0+c*0=0 := by simp
#print axioms ward
#print axioms restored
#print axioms null
end Box
