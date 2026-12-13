import Std
namespace Transfer
set_option maxHeartbeats 4000000

-- Signed charge and pulse constraints after clearing common scales.
theorem shape (x y : Int) :
    4*(x*x+x*y+y*y)-(x-y)*(x-y) = 3*((x+y)*(x+y)) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_comm]
  omega
theorem bound (x y : Int) (xy : 0<x*y) :
    (x-y)*(x-y)<x*x+x*y+y*y := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_comm] at *
  omega
theorem swapped (x y : Int) : (x-y)*(x+y)= -((y-x)*(y+x)) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_comm]
  omega
theorem gram (p q : Int) : p*q+q*(-p)=0 := by
  simp only [Int.mul_neg,Int.mul_comm];omega
theorem flux (g h a b k : Int) (u : a=k*g) (v : b=k*h) : a+b=k*(g+h) := by
  rw [u,v,Int.mul_add]
theorem noSignal (a b c : Int) (u : a=b*c) (v : c=0) : a=0 := by simp [u,v]
theorem phase (x y : Int) (u : x*x=y*y) : x=y ∨ x= -y := by
  have p : (x-y)*(x+y)=0 := by
    simp only [Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_comm] at *
    omega
  rcases Int.mul_eq_zero.mp p with h|h <;> omega
theorem rival (a : Int) (h : a≠0) : -4*a≠0 ∧ -a≠a := by omega
theorem shortAngle (x : Int) : (x+x)*(x+x)=4*(x*x) := by
  simp only [Int.add_mul, Int.mul_add];omega
theorem schur (z w t b q : Int) (u : w=z*z-t)
  (v : z*w=b*(3*(z*t)+4*q)) :
    z*(z*z)-z*t=b*(3*(z*t))+b*(4*q) := by
  rw [u,Int.mul_sub,Int.mul_add] at v
  exact v
theorem aligned (x y : Int) (h : (x-y)*(x-y)=0) : x=y := by
  rcases Int.mul_eq_zero.mp h with p|p <;> omega
theorem reference (x y z f : Int) (h : x+y+z=0) :
    (x-f)+(y-f)+(z-f) = -3*f := by omega
theorem ratio (a b : Int) (p : 14*a=b) : 15*a=a+b := by omega
theorem mass (a b : Int) (p : 14*a= -9*b) (h : b>0) : a<0 := by omega
theorem lineCount : 9*(11+10)=189 := by decide
theorem linked (x y z : Int) (h : 3*y=4*z-x) :
    9*(x*y)=3*(x*(4*z-x)) := by
  have w := congrArg (fun t => x*t) h
  change x*(3*y)=x*(4*z-x) at w
  rw [Int.mul_left_comm] at w
  omega

#print axioms shape
#print axioms bound
#print axioms swapped
#print axioms gram
#print axioms flux
#print axioms noSignal
#print axioms phase
#print axioms rival
#print axioms shortAngle
#print axioms schur
#print axioms aligned
#print axioms reference
#print axioms ratio
#print axioms mass
#print axioms lineCount
#print axioms linked
end Transfer
