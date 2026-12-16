import Std
namespace Geometry

-- Uniform scale changes the number of sites with linear coefficient three.
theorem count (x : Int) : (1+x)*(1+x)*(1+x) =
    1+3*x+3*x*x+x*x*x := by
  simp only [Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_one, Int.mul_assoc]
  omega

theorem decShape (a b c : Int) :
    (-2*a-2*b+4*c)+(-2*b-2*c+4*a)+(-2*c-2*a+4*b)=0 := by omega

theorem oneSubtraction (rho cost vol : Int) (h : rho+cost=0) :
    vol*(rho+cost)=0 ∧ vol*(3*rho+3*cost)=0 := by
  have q : 3*rho+3*cost=0 := by omega
  rw [h,q];simp

-- Algebraic identity under a product integral.
theorem skew (x y z : Int) :
    (x-y)*(x-y)*(x+y-2*z)=x*x*x+y*y*y-x*x*y-x*y*y-2*x*x*z-2*y*y*z+(2+2)*x*y*z := by
  simp only [Int.mul_add, Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_assoc,
      Int.mul_left_comm,Int.mul_comm]
  omega

-- Pair signed weights at offsets +d and -d.
theorem paired (terms : List (Int × Int)) (r : Int)
    (signs : ∀ y ∈ terms, 0 ≤ r*y.1-y.2) :
    (terms.map (fun y => y.2)).sum ≤ r*(terms.map (fun y => y.1)).sum := by
  induction terms with
  | nil => simp
  | cons h t ih =>
    have a := signs h (by simp)
    have b := ih (fun y k => signs y (by simp [k]))
    simp only [List.map_cons,List.sum_cons,Int.mul_add]
    omega

theorem skewObstruction (a b d : Int) (mass : d>0)
    (obstruction : a+b=d) : -b<a := by omega

-- Terms in the Duhamel trace after canceling uniform contributions.
theorem pairedTrace (base q qf qxf edge scalar fermion : Int)
    (s : scalar=base+q-2*qf-qxf)
    (f : fermion=base-edge) :
    scalar-fermion=q-2*qf-qxf+edge := by omega

theorem heat (a b m q v : Int)
    (shape : b=m-2*a-q) (velocity : v=m-a-q) (fall : v<0) :
    b=v-a ∧ b < -a := by omega

theorem electronic (m z s : Int) (pos : s>0) (residual : z-2*m=s) :
    2*m<z := by omega
#print axioms count
#print axioms decShape
#print axioms oneSubtraction
#print axioms skew
#print axioms paired
#print axioms skewObstruction
#print axioms pairedTrace
#print axioms heat
#print axioms electronic
end Geometry
