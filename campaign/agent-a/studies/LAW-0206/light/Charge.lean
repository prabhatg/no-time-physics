import Std

-- In ninths of unit charge squared, one generation contains one charged
-- lepton, three up-type and three down-type colored components.
theorem family (n : Nat) : 9*n+3*4*n+3*n = 24*n ∧ 9*(7*n) = 63*n := by omega

-- UV shear and magnetic log magnitudes in common factor 1/6.
theorem distinction (n : Nat) (h : 0<n) :
    6*(24*n) < 6*(63*n) := by omega

theorem inverse (x y z : Int) (h : x<y) (f : z ≤ x-y) : z<0 := by omega

#print axioms family
#print axioms distinction
#print axioms inverse
