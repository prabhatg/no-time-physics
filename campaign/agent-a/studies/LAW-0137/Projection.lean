import Std
open Std.Internal
namespace Projection
set_option maxRecDepth 50000
set_option maxHeartbeats 6000000

-- Counts in U(1) hyper units, quartic in thirds of alpha^2/m^4.
def logCoeff (nh nw : Int) := nh-8*nw
def contact (nh nw : Int) := nh+10*nw
theorem finiteSpectrum (nh nw : Int) : logCoeff nh nw=0 ↔ nh=8*nw := by
  unfold logCoeff; omega
theorem residual (nh nw : Int) (h : logCoeff nh nw=0) :
    contact nh nw=18*nw := by unfold logCoeff at h; unfold contact; omega
theorem bothNull (nh nw : Int) (h : logCoeff nh nw=0) (p : contact nh nw=0) :
    nh=0 ∧ nw=0 := by unfold logCoeff at h; unfold contact at p; omega
theorem localSign (nh nw : Int) (h : logCoeff nh nw=0) (p : nw>0) :
    0<contact nh nw := by rw [residual nh nw h]; omega
theorem rootProjector (w a m : Int) (ann : 2*a=w+2) (mob : 2*m=w-2) :
    a+m=w ∧ a-m=2 := by omega
theorem anomaly (v h : Int) (p : h=4*v) : 8*(5*v+h)=24*(3*v) := by omega
theorem betaWeight (hyp vec : Int) (p : hyp=8) (q : vec=1) :
    logCoeff hyp vec=0 ∧ contact hyp vec=18 := by subst hyp; subst vec; decide
theorem matchShift (j m z : Int) : 8*(j+4*z)-32*(m+z)=8*(j-4*m) := by omega
theorem oddProjection (w : Int) : (w-(-w))=2*w ∧ w-w=0 := by omega
theorem strictOdd (w : Int) (p : 0<w) : w-(-w)>0 := by omega

-- Finite positive winding weights. No unproved limits imported.
def weights (l : List (Nat × Nat)) := (l.map fun (n,w) => if n%2=1 then w else 0).sum
theorem evenSector (n w : Nat) (l : List (Nat × Nat)) :
    weights ((2*n,w)::l)=weights l := by simp [weights]
theorem oddSector (n w : Nat) (l : List (Nat × Nat)) :
    weights ((2*n+1,w)::l)=w+weights l := by
  have h : (2*n+1)%2=1 := by omega
  simp [weights,h]
theorem leading (w : Nat) (l : List (Nat × Nat)) (p : w>0) :
    0<weights ((1,w)::l) := by simp [weights]; omega
theorem windingAppend (l r : List (Nat × Nat)) :
    weights (l++r)=weights l+weights r := by induction l with
    | nil => simp [weights]
    | cons x l ih => simp [weights] at *; rw [ih, Nat.add_assoc]

-- Normalization of the finite threshold in a positive common denominator d.
def total (d h : Int) := 2*d+4*h
theorem between (d h : Int) (p : 0<h) (q : h<d) :
    2*d<total d h ∧ total d h<6*d := by unfold total; omega
theorem doubleBound (d a b : Int) (h : b<a) (g : 0<b) (s : a<d) :
    total d b<total d a ∧ total d a<3*total d b := by unfold total; omega
theorem reduction (d h r s : Int) (p : 3*h=4*r-s) :
    3*total d h=6*d+16*r-4*s := by unfold total; omega

-- Rigorous compact control with half-period at 1/2.
theorem latticeNumerics :
    (2:Rat)*16*(2+4*(1-8/49))*16 > 6*256+48*(4/3)*(4/3)*(4/3)*(4/3)*(3/2) := by decide
theorem overlap (p q a b : Int) (hp : p≤a) (hq : b≤q) (h : a<16*b) :
    p<16*q := by omega
theorem diagonal (a b : Int) : 2*a-b=0 ↔ b=2*a := by omega
theorem twoCharges (c : Int) : 6*c=6 ↔ c=1 := by omega
theorem alternative (a b c : Int) (h : 2*a=b) (j : c≠b) : 2*a≠c := by omega
theorem contactShift (a b c : Int) : 2*(a+4*c)-(b+2*c)=2*a-b+6*c := by omega

#print axioms finiteSpectrum
#print axioms residual
#print axioms bothNull
#print axioms localSign
#print axioms rootProjector
#print axioms anomaly
#print axioms betaWeight
#print axioms matchShift
#print axioms oddProjection
#print axioms strictOdd
#print axioms evenSector
#print axioms oddSector
#print axioms leading
#print axioms windingAppend
#print axioms between
#print axioms doubleBound
#print axioms reduction
#print axioms latticeNumerics
#print axioms overlap
#print axioms diagonal
#print axioms twoCharges
#print axioms alternative
#print axioms contactShift
end Projection
