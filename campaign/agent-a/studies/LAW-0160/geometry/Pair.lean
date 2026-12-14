import Std
namespace QuadPair
theorem detTwo :
   ((-79 : Int)*(-23) - (-53)*(-19))*17=10*153*9 := by decide +kernel
theorem linear (x y : Int) (h : -79*x-323*y = 0)
    (k : -53*x-391*y = 0) : x = 0 ∧ y = 0 := by omega
theorem dual (x y : Int) (h : -79*x-53*y = 0)
    (k : -323*x-391*y = 0) : x = 0 ∧ y = 0 := by omega
theorem slope (s : Int) (eff : 1200 ≤ s) : 168-s < 0 := by omega
theorem center (a b : Int) (h : a % 4 = 1) (k : b % 4 = 3) :
    (a-b)%4 = 2 ∧ (2*a)%4 = 2 ∧ (2*b)%4 = 2 ∧ (a+b)%4 = 0 := by omega
theorem chiral (a b c d u : Int) :
    (2*(a+b+c+d)+2*u)%2=0 := by omega
#print axioms detTwo
#print axioms linear
#print axioms dual
#print axioms slope
#print axioms center
#print axioms chiral
end QuadPair
