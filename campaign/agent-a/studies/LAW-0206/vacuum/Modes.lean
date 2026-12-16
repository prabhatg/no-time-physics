import Std
namespace Modes

-- Twice the flat and curvature weights of one massive neutral vector,
-- plus minimally coupled neutral real scalars and four-component spinors.
theorem companions (s f : Int) (a : 3+s-4*f=0) (b : -3+s+2*f=0) :
    s=1 ∧ f=1 := by omega

-- Constant field log coefficient in sixths.
theorem price (s f : Int) (a : s=150) (b : f=75) :
    s+4*f=450 ∧ s+4*(f+1)=454 := by omega

-- Four times the current direction w=(1,1/4).
theorem null (a b : Int) :
    (4*a+b)*(4*a+b) + (a-4*b)*(a-4*b)=17*(a*a+b*b) := by
  have ha : 4*a=a+a+a+a := by omega
  have hb : 4*b=b+b+b+b := by omega
  rw [ha,hb]
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_comm]
  omega

-- Strictly ordered secant and endpoint tangent imply no common linear correction.
theorem slope (d c x y s : Int) (h : d < c)
    (p : x+d=s) (q : y+c=s) : x>y := by omega

#print axioms companions
#print axioms price
#print axioms null
#print axioms slope
end Modes
