import Std
-- D and W expressed in common ticks. 99*65/1600 over 17/16.
theorem avg (D W unit : Int) (h : 1600*D ≥ 6435*unit)
    (g : 16*W ≤ 17*unit) : 340*D ≥ 1287*W := by omega
theorem near (D W : Int) (h : 340*D ≥ 1287*W) (g : 0 ≤ W) :
    1000*(4*W-D) ≤ 54*(4*W) := by omega
-- Common ticks for the two disjoint portions of the support.
theorem high (u L H : Int) (p : 1600*(4*L+2*H) ≥ 6435*u)
    (q : 16*(L+H) ≤ 17*u) : 3200*H ≤ 365*u := by omega
#print axioms avg
#print axioms near
#print axioms high
