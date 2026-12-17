import Std
namespace Embedding
-- Six times coefficient of g^3/(16π²), fundamental multiplets.
def b6 (n d s : Int) := 4*d+s-22*n
theorem actual (h : Int) (a : h=0 ∨ h=1) :
    b6 3 6 (12*h) = -42 + 12*h ∧ b6 3 6 (12*h) < 0 := by
  unfold b6
  omega
theorem pack (d s h : Int) :
    b6 3 (6+d) (12*h+s) < 0 ↔ 4*d+s+12*h < 42 := by
  unfold b6
  omega
theorem promoted (n : Int) :
    b6 n (64+11+3+6+5) (64+22+2+10) < 0 ↔ 21 ≤ n := by
  unfold b6
  omega
-- The upper logarithmic interval is assumed nonempty. Cleared tick units.
theorem boundary (low high slope width : Int) (a : low>0)
    (b : slope≤0) (c : width>0) (d : high=low-slope*width) : high>0 := by
  have h : 0 ≤ (-slope)*width := Int.mul_nonneg (by omega) (by omega)
  rw [Int.neg_mul] at h
  omega
-- Each residue has zero trace independently. Singlet and integer
-- electric charges occupy residue zero.
theorem residues (p1 m1 p2 m2 : Nat)
    (a : p1=2*m2) (b : m1=2*p2) :
    p1+m1=2*(p2+m2) := by omega
theorem tower (p1 m1 p2 m2 : Nat)
    (a : p1=2*m2) (b : m1=2*p2)
    (c : p1+m1=3*3) (_d : p2+m2=3*3) : False := by omega
theorem partners (extra1 extra2 : Nat)
    (a : 9+extra1=2*(9+extra2)) : extra1 ≥ 9 := by omega
#print axioms actual
#print axioms pack
#print axioms promoted
#print axioms boundary
#print axioms residues
#print axioms tower
#print axioms partners
end Embedding
