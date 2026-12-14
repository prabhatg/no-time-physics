import Std
namespace Relations

-- Cleared two-energy formula. y is return 2, x is return 1.
-- u, v, w are successive positive light-cone components; m denotes mass squared.
theorem weighted (u v w a e : Int) (first : v=u+2*a) (second : w=v+2*e) :
    e*u + a*w = (a+e)*v := by
  rw [second,first]
  simp only [Int.mul_add,Int.add_mul,Int.mul_left_comm e 2,Int.mul_left_comm a 2,
    Int.mul_comm e a]
  omega

theorem weightedReturn (X Y L D a e : Int) (x : X=a*L) (y : Y=e*L)
    (c : D=X+Y) : D=(a+e)*L := by
  rw [c,x,y,Int.add_mul]

-- Algebra on reciprocal return readings X=a/x and Y=e/y after denominators clear.
theorem average (u v w a e X Y m : Int)
    (x : X*m=u*v) (y : Y*m=v*w) (first : v=u+2*a) (second : w=v+2*e) :
    (e*X+a*Y)*m = (a+e)*(v*v) := by
  rw [Int.add_mul,Int.mul_assoc,Int.mul_assoc a,x,y,Int.mul_comm v w,
      ← Int.mul_assoc,← Int.mul_assoc a,← Int.add_mul,weighted u v w a e first second,Int.mul_assoc]

theorem ratioProduct (v w : Int) : (v*w)*(v*w)=(v*v)*(w*w) := by
  rw [Int.mul_assoc,Int.mul_left_comm w v,Int.mul_assoc]

theorem missingRay (u v l : Int) :
    (u-2*l)*v = u*v - 2*(l*v) := by
  rw [Int.sub_mul,Int.mul_assoc]

theorem identified (B F J v h : Int)
    (ray : F=J*B) (shell : J*v-2*F=h*(v-2*B)) (positive : 0 < v-2*B) :
    J=h := by
  have e : (J-h)*(v-2*B)=0 := by
    rw [Int.sub_mul,← shell,Int.mul_sub,Int.mul_left_comm J 2,← ray]
    omega
  rcases Int.mul_eq_zero.mp e with a|a <;> omega

theorem scale (x y z : Int) (k : Int) (pos : 0 < k)
    (h : k*x-k*y>k*z) : x-y>z := by
  apply Classical.byContradiction
  intro h'
  have t := Int.mul_le_mul_of_nonneg_left (show x-y ≤ z by omega) (Int.le_of_lt pos)
  rw [Int.mul_sub] at t
  omega
#print axioms weighted
#print axioms weightedReturn
#print axioms average
#print axioms ratioProduct
#print axioms missingRay
#print axioms identified
#print axioms scale
end Relations
