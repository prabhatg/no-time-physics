import Std
namespace Recoil

-- Energy ticks summed over three coordinates of a sector.
theorem radial (x y z : Int) (hx : 30 < x) (hy : -5 < y) (hz : -5 < z) :
    20 < x + y + z := by omega

-- The signed charged image equals the infinite positive loss minus
-- the finite positive loss. Account for the integral's quadrature error.
theorem image (l r q f L R : Int)
    (h : l-1 ≤ q ∧ q ≤ r+1) (s : L ≤ f ∧ f ≤ R) :
    l-1-R ≤ q-f ∧ q-f ≤ r+1-L := by omega

theorem recalibrate (T E rest loss : Int) :
    (T - loss + rest) - (E + rest) = (T - E) - loss := by omega

theorem tensor (f x y z err : Int)
    (a : -err ≤ f-x ∧ f-x ≤ err)
    (b : -err ≤ x-y ∧ x-y ≤ err)
    (c : -err ≤ y-z ∧ y-z ≤ err) :
    -(3*err) ≤ f-z ∧ f-z ≤ 3*err := by omega

theorem required (gap pred lower target delta : Int)
    (q : lower ≤ gap) (u : pred ≤ target)
    (passes : 100 * (gap-delta) ≤ 101 * pred) :
    100 * lower - 101 * target ≤ 100 * delta := by omega

#print axioms radial
#print axioms image
#print axioms recalibrate
#print axioms tensor
#print axioms required
end Recoil
