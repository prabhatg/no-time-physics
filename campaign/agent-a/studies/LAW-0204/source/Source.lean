import Std
namespace Source
-- C-even source sandwich of one photon, in either real component.
theorem forbidden (a : Int) (even_odd : a = -a) : a = 0 := by omega
-- A C-odd pair source times an odd photon is permitted.
theorem oddAllowed (a : Int) : a = -(-a) := by omega
-- Polarization identity for the two emission orders in that matrix element.
theorem pairCancellation (u v l : Int) (h : u = -v) :
    u*l + v*l = 0 := by rw [h,Int.neg_mul]; omega
-- A source matching two demands κ b=a and κ d=c must satisfy this minor.
theorem incompatible (a b c d k : Int) (h : a*d ≠ c*b)
    (ha : k*b = a) (hc : k*d = c) : False := by
  apply h
  rw [← ha,← hc,Int.mul_assoc,Int.mul_assoc,Int.mul_comm b d]
-- One universal change to the metric cannot erase different pole errors.
theorem common (a b z : Int) (h : a ≠ b) (ha : a + z = 0)
    (hb : b + z = 0) : False := by omega
#print axioms forbidden
#print axioms oddAllowed
#print axioms pairCancellation
#print axioms incompatible
#print axioms common
end Source
