import Std
namespace Spin

-- Noncommutative operator arithmetic. The compressed hard block and the
-- external soft block can be embedded into one endomorphism ring.
class Ops (M : Type) extends Add M, Mul M, Sub M, Zero M where
  comm : ∀ x y : M, x+y = y+x
  assoc : ∀ x y z : M, x*y*z = x*(y*z)
  plus : ∀ x y z : M, x*(y+z) = x*y+x*z
  addMul : ∀ x y z : M, (x+y)*z = x*z+y*z
  difference : ∀ x y z : M, x*(y-z) = x*y-x*z
  subMul : ∀ x y z : M, (x-y)*z = x*z-y*z
  sumSub : ∀ x : M, x+x-x=x
  cancel : ∀ x : M, x-x = 0
  rearrange : ∀ x y z w : M, x-y+(z-w)=x+z-(y+w)
  timesZero : ∀ x : M, x*0 = 0
  noTwo : ∀ x : M, x+x=0 → x=0

open Ops
variable {M : Type} [Ops M]
-- Ginsparg-Wilson at the hard block E. D denotes its inverse relative
-- to that block. h is gamma5 there.
theorem inverse (h E D : M) (hw : h*E + E*h=E*h*E)
    (l : D*E*h = h) (r : h*(E*D) = h) :
    D*h+h*D=h := by
  have t := congrArg (fun a => D*a*D) hw
  change D*(h*E+E*h)*D = D*(E*h*E)*D at t
  rw [plus,addMul,assoc D h E |>.symm,assoc D E h |>.symm,
      assoc (D*h) E D,assoc D h (E*D),r,l,
      assoc D (E*h) E |>.symm,assoc D E h |>.symm,l,assoc h E D,r] at t
  exact t

-- C and B are first-order vertex blocks. T is the second-order contact.
-- Prove GW cancellation before any Wick average.
theorem protect (g h T B C E D : M)
    (contact : g*T+T*g=B*h*C)
    (outgoing : g*B=B*h*E-B*h)
    (incoming : C*g=E*h*C-h*C)
    (inverseGW : D*h+h*D=h)
    (l : D*(E*h) = h) (r : h*(E*D) = h) :
    g*(T-B*D*C)+(T-B*D*C)*g=0 := by
  have t : g*(B*D*C)+B*D*C*g=B*h*C := by
    rw [← assoc,← assoc,outgoing,assoc (B*D) C g,incoming,subMul,subMul,difference,
        assoc (B*h) E D,assoc B h (E*D),r,← assoc (B*D) (E*h) C,
        assoc B D (E*h),l,← assoc (B*D) h C,assoc B D h,assoc B h D,
        rearrange,← addMul (B*(h*D)),← plus B (h*D)]
    have v : h*D+D*h=h := by rw [comm,inverseGW]
    rw [v,sumSub]
  rw [difference,subMul,rearrange,t,contact,cancel]

theorem noMass (g X : M) (h : g*X+X*g=0) (diag : X*g=g*X)
    (invol : g*(g*X)=X) : X=0 := by
  rw [diag] at h
  have z := noTwo _ h
  rw [← invol,z,timesZero]

-- Integer-grid arithmetic for the diagram coefficients.
theorem scalar (z : Int) : 4*z-z=3*z := by omega
theorem poleLog (mass kinetic : Int) (h : mass=4*kinetic) :
    mass-kinetic=3*kinetic := by omega
theorem wilson (z vertex f : Int) (h : vertex=z-2*f) :
    2*z-vertex=z+2*f := by omega
theorem parity (sites : Int) : 2*sites - 2*sites = 0 := by omega

#print axioms inverse
#print axioms protect
#print axioms noMass
#print axioms scalar
#print axioms poleLog
#print axioms wilson
-- Replacing the Dirac square by its normalized spin trace. For two
-- eigenvalues of equal multiplicity the obstruction is a square.
theorem mismatch (x y : Int) :
    (x+y)*(x+y)-4*x*y = (x-y)*(x-y) := by
  rw [show (4:Int)=1+1+1+1 by decide]
  simp only [Int.one_mul,Int.mul_one,Int.mul_add,Int.mul_sub,Int.add_mul,Int.sub_mul,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem chargedPair (x : Int) : x + (-x) = 0 ∧ x^3 + (-x)^3 = 0 := by
  simp [Int.pow_succ, Int.neg_mul, Int.mul_neg] <;> omega

#print axioms mismatch
#print axioms chargedPair
end Spin
