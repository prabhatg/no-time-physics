import Std
namespace Hidden

-- Matrix or compatible rectangular blocks embedded in square matrices.
class Algebra (M : Type) extends Mul M, Add M, OfNat M 0 where
  assoc : ∀ a b c : M, a*b*c = a*(b*c)
  right : ∀ a : M, a*0=0
  plus : ∀ a b c : M, (a+b)*c=a*c+b*c
  vanish : ∀ a : M, a+0=a
open Algebra
variable {M : Type} [Algebra M]
theorem dark (X F A B C D V : M)
  (h : X*V=F) (i : B*V=0) (j : D*V=0) :
  (X+(A*B+C*D))*V=F := by
  rw [plus, plus,h,assoc,assoc C D V,i,j,right,right,vanish,vanish]

-- Clear units. One component of q-mu T-mu-nu.
-- p,q denote the same component of incoming and transfer momenta.
-- d is p dot q, s is p squared, t is q squared.
theorem ward (p q d s t m : Int) :
 (d+t)*p+d*(p+q)-q*(s+d+m)=p*(s+2*d+t+m)-(p+q)*(s+m) := by
  have h : 2*d=d+d := by omega
  rw [h]
  simp only [Int.mul_add,Int.add_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem transverse (x y z t : Int) :
 x*((x*x+y*y+z*z+t*t)-x*x) - y*(y*x)-z*(z*x)-t*(t*x) = 0 := by
  simp only [Int.mul_add,Int.mul_sub,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem traceFree (cut low high scale : Int) :
 scale*((cut-low)-(cut-high))=scale*(high-low) := by
  have h : (cut-low)-(cut-high)=high-low := by omega
  rw [h]

theorem identify (x y k : Int) (h : x*k=y*k) (nonzero : k≠0) : x=y := by
  have z : (x-y)*k=0 := by rw [Int.sub_mul,h]; omega
  rcases Int.mul_eq_zero.mp z with w|w <;> omega

#print axioms dark
#print axioms ward
#print axioms transverse
#print axioms traceFree
#print axioms identify
end Hidden

namespace Tower
def moment (a b c d e : Int) (r : Int) :=
   a+b*r+c*r*r+d*r*r*r+e*r*r*r*r
def weighted (a _b c d e : Int) (r : Int) :=
   -a+c*r*r+2*d*r*r*r+3*e*r*r*r*r
theorem vac :
    moment 64 (-128) 84 (-22) 2 1 = 0 ∧
    moment 64 (-128) 84 (-22) 2 2 = 0 ∧
    moment 64 (-128) 84 (-22) 2 4 = 0 ∧
    weighted 64 (-128) 84 (-22) 2 4 = 0 := by decide
theorem grav :
    moment (-28) 64 (-47) 11 0 1 = 0 ∧
    moment (-28) 64 (-47) 11 0 2 = 0 ∧
    weighted (-28) 64 (-47) 11 0 2 = 16 := by decide
theorem bControl :
    5-8+3=(0:Int) ∧ 5-8*4+3*9=(0:Int) ∧
    5-8*16+3*81=(120:Int) := by decide
theorem magnetic : (64+84+2)+4*(64+11)=(450:Int) := by decide
#print axioms vac
#print axioms grav
#print axioms bControl
#print axioms magnetic
end Tower

namespace Tower
-- Units multiplied by 90. The aggregated square is sum S (6 xi - 1)^2.
theorem fixedWave (a b s f y : Int) (u : a= -3*s-9*f)
  (v : b=s+3*f-10*y) (_hs : s≥0) (hf : f≥0) (matter : s+f>0)
  (square : y≥0) : a<0 ∧ a+3*b= -30*y ∧ 3*b ≤ -a ∧ a+b < 0 := by
  omega
#print axioms fixedWave
end Tower
