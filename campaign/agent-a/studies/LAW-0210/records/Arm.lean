import Std
namespace PhasePair
theorem twoSigns (p l b u v : Int) (h : u=p*l+b) (k : v=p*l-b) :
    u+v=2*(p*l) ∧ u-v=2*b := by omega
theorem shift (p l b d : Int) :
    p*(l-d)+(b+p*d)=p*l+b ∧ -p*(l-d)+(b-p*d)= -p*l+b := by
    rw [Int.mul_sub, Int.neg_mul, Int.mul_sub, Int.neg_mul];omega
#print axioms twoSigns
#print axioms shift
end PhasePair
