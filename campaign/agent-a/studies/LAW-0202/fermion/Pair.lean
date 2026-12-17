import Std
namespace Pair

-- All numbers in a common cleared unit.
-- Multiply the longitudinal projection by the squared transfer.
-- A transverse addition drops out regardless of amplitude t.
theorem latticeWard (a b q t : Int) :
    a*(a*q+b*t)+b*(b*q-a*t)=(a*a+b*b)*q := by
  simp only [Int.mul_add,Int.mul_sub,Int.add_mul,Int.mul_comm,
    Int.mul_left_comm,Int.mul_assoc]
  omega

-- The difference vertex plus the quadratic contact for a common change in two phases.
theorem contact (x y : Int) :
    (x-y)*(x-y) = x*x-(x*y+x*y)+y*y := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_comm]
  omega

-- Pole denominators combined as a difference of squares.
theorem recoil (e x : Int) :
  (e+x)*(e-x)=e*e-x*x ∧ (e+x)+(e-x)=e+e := by
  simp only [Int.mul_sub,Int.add_mul,Int.mul_add,Int.mul_comm]
  omega

-- Original squared-frequency contribution at one node cancels its boost.
theorem mass (e p h y m : Int) (a : e*e=h*h+p*p) (b : y*y=m*m+p*p) :
    e*e-y*y=h*h-m*m := by omega

-- If the freely degenerate shells are separated by a radius index, the replacement
-- leaves every first-order exchange matrix element on shell.
def transport (r s : Nat) (lab rest : Int) := if r=s then lab else rest
theorem onShell (r s : Nat) (lab rest x y : Int)
    (split : r ≠ s → x ≠ y) (h : x=y) :
    transport r s lab rest=lab := by
  have t : r=s := by
    by_cases u : r=s
    · exact u
    · exact False.elim (split u h)
  simp [transport,t]

-- Constant-mass transport cancels exactly on the diagonal-shell Born term.
theorem born (d h v w : Int) (a : d*v=h*w) :
    (d+d)*v=(h+h)*w := by
  rw [Int.add_mul,Int.add_mul,a]

-- A basis rotation commutator has zero diagonal on a free energy shell.
theorem commutator (x y u : Int) (h : x=y) : x*u-u*y=0 := by
  rw [h,Int.mul_comm]; omega

-- Residue identity after expanding c(c-u)/u near a simple pole.
theorem residue (a b c : Int) :
    c*(c-(a-b))=c*c-c*a+c*b := by
  rw [Int.mul_sub,Int.mul_sub]
  omega

#print axioms latticeWard
#print axioms contact
#print axioms recoil
#print axioms onShell
#print axioms born
#print axioms commutator
#print axioms residue
end Pair
