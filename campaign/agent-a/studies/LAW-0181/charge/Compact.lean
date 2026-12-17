import Std
namespace Compact
theorem gaussTail (n e f : Int) : n-(e-f)=(n-1)-((e-1)-f) := by omega
theorem gaussHead (n e f : Int) : n-(e-f)=(n+1)-(e-(f-1)) := by omega
theorem loopNeutral (e f : Int) : e-f=(e-1)-(f-1) := by omega
theorem axisUnique (q r u v : Int) (h : 4*q+r=4*u+v)
  (a : 0≤r) (b : r<4) (c : 0≤v) (d : v<4) : q=u ∧ r=v := by omega
theorem stepWrap (q : Int) : 4*q+3+1=4*(q+1) := by omega
theorem bounds (j M : Int) : (-4*M≤j ∧ j≤4*M) ↔ j.natAbs ≤ (4*M).toNat ∧ 0≤M := by omega
theorem recoil (a b c : Int) (h : a+b+c=0) : a= -b-c := by omega
theorem contrast (zero pi : Int) (hi : zero≥460542) (lo : pi≤925) : zero-pi≥459617 := by omega
#print axioms gaussTail
#print axioms gaussHead
#print axioms loopNeutral
#print axioms axisUnique
#print axioms stepWrap
#print axioms bounds
#print axioms recoil
#print axioms contrast
end Compact
