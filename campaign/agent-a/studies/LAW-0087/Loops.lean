import Std
namespace Loops
theorem split (g a b : Int) (h : a+b=g) :
    8*a+8*b=8*g ∧ a+b=g := by omega
theorem quarter (x y z t : Int) :
    (y-t,x-z) = (-(t-y),x-z) := by
  apply Prod.ext <;> dsimp <;> omega
theorem baseline (x y z t b : Int) :
    ((x+b)-(z+b),(t+b)-(y+b))=(x-z,t-y) := by
  simp only [Prod.mk.injEq]
  omega
theorem flip_pair (x y : Int) : (-x)*(-y)=x*y := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
theorem flip_triple (x y z : Int) : (-x)*(-y)*(-z)= -(x*y*z) := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
theorem obstruction (f g y d : Int) (h : 2*d < f-g)
    (a : f-y ≤ d) (b : y-g ≤ d) : False := by omega
theorem echo (n : Nat) : (n+2)%2=n%2 := by omega
theorem echo_tag : (-1:Int)^3 = -1 ∧ (-1:Int)^2 = 1 := by decide
theorem endpoints (x y m : Int) (hx : x≤m) (hy : y≤m) (h : x+y=2*m) :
    x=m ∧ y=m := by omega
theorem zero_loss (x y : Int) (hx : 0≤x) (hy : 0≤y) (h : x+y=0) :
    x=0 ∧ y=0 := by omega
theorem tilt : (3:Int)^2+4^2=5^2 ∧ 3+(-3:Int)=0 ∧ 3^2+(-3:Int)^2=18 := by decide
theorem first_sine : (2*3*4:Int)^2+(3^2-4^2)^2=25^2 := by decide
theorem second_sine : (2*5*12:Int)^2+(5^2-12^2)^2=169^2 := by decide
theorem third_sine : (2*8*15:Int)^2+(8^2-15^2)^2=289^2 := by decide
theorem chiral_gap : 1132*(25*169*289:Nat) < 2000*24*120*240 ∧
    2000*24*120*240 < 1133*(25*169*289:Nat) := by decide
theorem loop_gap : 100*2*24^2*120^2*9 > 2*(25^2*169^2*25:Nat) := by decide
theorem rod (c s : Int) (h : c*c+s*s=25) :
    (5+c)*(5+c)+s*s=50+10*c := by
  simp only [Int.add_mul, Int.mul_add]
  omega
end Loops
