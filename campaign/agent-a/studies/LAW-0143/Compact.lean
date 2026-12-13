import Std
namespace Compact
set_option maxHeartbeats 4000000

-- Hodge count and Ward exclusions, doubled spins.
theorem zeroModes (l c : Int) :
    5+3*l+(l-1)+1+2*c+1+2*(c+1) = 8+4*(l-1)+4*(c+1) := by omega
theorem projected (l c : Int) :
    8+4*(l-1)+4*(c+1) = 12+4*(l-2+c+1) := by omega
theorem quintic (c : Int) (e : 2*(1-c) = -200) :
    c=101 ∧ 4*(c+1)=408 ∧ 8+4*(c+1)=416 := by omega
theorem bicubic (c : Int) (e : 2*(2-c) = -162) :
    c=83 ∧ 4*(c+1)=336 ∧ 12+4*(c+1)=348 := by omega
theorem tetra (c : Int) (e : 2*(4-c) = -128) :
    c=68 ∧ 4*(c+3)=284 ∧ 20+4*(c+1)=296 := by omega
theorem hyper (j : Nat) (a : j ≤ 3) (h : 4 ≤ 0+j) : False := by omega
theorem vv (i j : Nat) (a : i ≤ 1) (b : j ≤ 1) (h : 4 ≤ i+j) : False := by omega
theorem active (j : Nat) (a : j=0 ∨ j=1 ∨ j=3) (b : 4 ≤ 1+j) : j=3 := by omega
theorem genericCount (z n : Nat) (nz : 0<z) (h : n=12+z) : n>12 := by omega
theorem twoOrThree (a b c : Int) (p : a+b+c=0) (q : a*b*c≠0) :
    a<0 ∨ b<0 ∨ c<0 := by
  have u : c≠0 := by intro h; simp [h] at q
  omega
theorem bothSigns (a b c : Int) (p : a+b+c=0) (q : a*b*c≠0) :
    a>0 ∨ b>0 ∨ c>0 := by
  have u : c≠0 := by intro h; simp [h] at q
  omega
theorem invisible (b q : Int) (n : b≠0) (h : b*q=0) : q=0 :=
  (Int.mul_eq_zero.mp h).resolve_left n
theorem axial (b d : Int) (h : 3*b=2*d) (u : d>0) : 0<b ∧ b<d := by omega
theorem localized (r a : Int) (u : r>4*a) (v : r> -4*a) :
    r-4*a>0 ∧ r+4*a>0 := by omega
theorem relativeAdvance (a : Int) (h : a≠0) :
    (-4*a<0 ∧ 4*a>0) ∨ (4*a<0 ∧ -4*a>0) := by omega

#print axioms zeroModes
#print axioms projected
#print axioms quintic
#print axioms bicubic
#print axioms tetra
#print axioms hyper
#print axioms vv
#print axioms active
#print axioms genericCount
#print axioms twoOrThree
#print axioms bothSigns
#print axioms invisible
#print axioms axial
#print axioms localized
#print axioms relativeAdvance
end Compact
