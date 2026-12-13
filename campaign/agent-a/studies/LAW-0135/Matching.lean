import Std
namespace Matching

-- Quartics, in common subunits after multiplying by 90.
def ca (f s : Int) := 16*f + 14*s
def cb (f s : Int) := 28*f + 2*s
theorem split (f s : Int) : cb f s - ca f s = 12*(f-s) := by unfold ca cb; omega
theorem equalMass (f s : Int) : cb f s = ca f s ↔ f=s := by unfold ca cb; omega
theorem threshold (f : Int) : cb f f = 30*f ∧ ca f f = 30*f := by unfold ca cb; omega
theorem commonShift (f s t : Int) : cb f s+t = ca f s+t ↔ f=s := by
  unfold ca cb; omega
theorem sign (f s : Int) : ca f s < cb f s ↔ s < f := by unfold ca cb; omega
theorem heavyPartner (f : Int) : cb f 0 - ca f 0 = 12*f := by rw [split]; omega

-- The vector pair has four Dirac fields and five complex scalars.
theorem vectorQuartic (f : Int) : 261*f+4*(16*f)+5*(7*f)=360*f ∧
    243*f+4*(28*f)+5*f=360*f := by omega
theorem hyperSextic (f : Int) : 64*f+2*(31*f)=126*f ∧
    104*f+2*(11*f)=126*f := by omega
theorem vectorSextic (f : Int) : -411*f+4*(64*f)+5*(31*f)=0 ∧
    -471*f+4*(104*f)+5*(11*f)=0 := by omega

-- A and B denote kappa times quartic coefficients in sextic units.
def gap6 (a b c d : Int) := 3*c-d+b-5*a
theorem pullback (a b c d : Int) :
    gap6 a b (c+6*a) (d+4*a+2*b) = 3*c-d+9*a-b := by
  unfold gap6; omega
theorem hyperOnG (a c : Int) : gap6 a a (c+6*a) (c+6*a)=2*(c+4*a) := by
  unfold gap6; omega
theorem noCancel (a c : Int) (p : a ≥ 0) (q : c > 0) :
    gap6 a a (c+6*a) (c+6*a)>0 := by rw [hyperOnG]; omega
theorem tensionTune (a c : Int) : gap6 a a c c=0 ↔ c=2*a := by
  unfold gap6; omega
theorem bothPrescriptions (a c : Int)
    (h : gap6 a a c c=0) (j : gap6 a a (c+6*a) (c+6*a)=0) :
    a=0 ∧ c=0 := by unfold gap6 at *; omega

-- Scalar and photon squared speeds, denominators cleared.
theorem magneticConstraint (u a c x : Int) (positive : x > 0)
    (equal : (u+x*a)*a = u*(a-x*c)) : u*c+a*a=0 := by
  rw [Int.add_mul,Int.mul_sub,Int.mul_assoc x a a,
      show u*(x*c) = x*(u*c) by ac_rfl] at equal
  have h : x*(u*c+a*a)=0 := by rw [Int.mul_add]; omega
  rcases Int.mul_eq_zero.mp h with h|h <;> omega

theorem eos (p r dp dr : Int) (z : r*dp+p*dr=0) : r*dp = -(p*dr) := by omega

theorem ward (x y t : Int) : x*(t*y) - y*(t*x) = 0 := by
  rw [show x*(t*y)=y*(t*x) by ac_rfl]; omega

theorem branch (a b : Int) (p : 0 < a) (q : 0 ≤ b) : 0 < a+b := by omega
theorem saddle : (4-1: Int)*(4-5) < 0 ∧ (4-1: Int)*(4-1)>0 := by decide

theorem sameChirality (x y q : Int) (h : x=q) (k : y=q) : x*y=q*q := by rw [h,k]

-- Any number of individually split species can give a net cancellation.
theorem accidental (f s g t : Int) :
    cb f s + cb g t = ca f s + ca g t ↔ f+g=s+t := by unfold ca cb; omega

#print axioms split
#print axioms equalMass
#print axioms threshold
#print axioms commonShift
#print axioms sign
#print axioms heavyPartner
#print axioms vectorQuartic
#print axioms hyperSextic
#print axioms vectorSextic
#print axioms pullback
#print axioms hyperOnG
#print axioms noCancel
#print axioms tensionTune
#print axioms bothPrescriptions
#print axioms magneticConstraint
#print axioms eos
#print axioms ward
#print axioms branch
#print axioms saddle
#print axioms sameChirality
#print axioms accidental
end Matching
