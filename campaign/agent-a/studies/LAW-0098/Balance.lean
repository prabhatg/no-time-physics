import Std
namespace Compact

-- Coefficients and derivatives in common integer units at x = 1.
theorem fit (a b c D P : Int)
    (zero : a+b+c+D=0) (atRest : a+2*b+3*c+P=0) :
    b=D-P-2*c ∧ a=c+P-2*D := by omega

theorem curvature (a b c D P Q : Int)
    (zero : a+b+c+D=0) (atRest : a+2*b+3*c+P=0) :
    a+4*b+9*c+Q=2*c+2*D-3*P+Q := by omega

theorem scaleFree (a b c d : Int) (flux : 0<c) (winding : 0≤b)
    (zero : a+b+c+d=0) (atRest : a+2*b+3*c+4*d=0) :
    a+4*b+9*c+16*d= -2*(b+c) ∧ a+4*b+9*c+16*d<0 := by omega

theorem wound (x y s r : Int) (posX : x>0) (posY : y>0)
    (hs : s=x+y) (hr : r=y-x) : -s < r ∧ r < s := by omega

theorem shape (x y s r : Int)
    (hs : s=x+y) (hr : r=y-x) (lo : -s<r) (hi : r<s) : 0<x ∧ 0<y := by omega

-- Linearized mirror coupling cancels, the curvature can be arbitrary.
theorem reflected (d h : Int) : (d+h)+(-d+h)=2*h := by omega
theorem imbalance (w v d : Int) : w*d+v*(-d)=(w-v)*d := by
  rw [Int.sub_mul,Int.mul_neg];omega

-- A common slope and a profile displacement cannot both force distinct clock slopes to zero.
theorem separated (x y z : Int) (h : x≠y) : ¬(x+z=0 ∧ y+z=0) := by omega

-- Homogeneous gauge orbit integrated over an exact cycle.
theorem virial (e b start finish : Int) (closed : start=finish)
    (vir : finish-start=e-2*b) : 3*(e-b)=e+b := by omega

theorem transfer (x y z dx dy dz : Int) (h : dx+dy+dz=0) :
    (x+dx)+(y+dy)+(z+dz)=x+y+z := by omega

theorem modes (i j : Int) (one : i>0) (two : j>0) : i+j>0 := by omega

theorem detector (a b c d u v : Int) (ha : a+b=c+d) (hb : d+u=b+v) :
    a+u=c+v := by omega

theorem family : 6*1+3*(-4:Int)+3*2+2*(-3)+6=0 ∧
    6*1^3+3*(-4:Int)^3+3*2^3+2*(-3)^3+6^3=0 ∧
    (2:Int)-4+2=0 ∧ (3:Int)-3=0 := by decide

end Compact
#print axioms Compact.fit
#print axioms Compact.curvature
#print axioms Compact.scaleFree
#print axioms Compact.wound
#print axioms Compact.shape
#print axioms Compact.reflected
#print axioms Compact.imbalance
#print axioms Compact.separated
#print axioms Compact.virial
#print axioms Compact.transfer
#print axioms Compact.modes
#print axioms Compact.detector
#print axioms Compact.family
