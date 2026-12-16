import Std
theorem common_norm (base overlap correction : Int) (h : overlap = 0) :
    base+2*overlap+correction=base-2*overlap+correction := by omega

theorem jump_matters (kin body jump : Int) (h : kin+body+jump=0)
    (n : jump ≠ 0) : kin+body ≠ 0 := by omega

theorem trans (longitudinal transverse tr : Int)
    (h : longitudinal+2*transverse=tr) (l : longitudinal=0) :
    tr=2*transverse := by omega
#print axioms common_norm
#print axioms jump_matters
#print axioms trans
