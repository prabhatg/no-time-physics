import Std
namespace Gate
theorem openCone (a b : Int) (x : 2 ≤ b) (y : a-b ≤ 40)
    (z : 21*b < a) : False := by omega
theorem sample : 1764*21<436921 := by decide +kernel
theorem rationalBound (C s : Int) (p : 21≤C) (q : 2≤s) : 40<C*s := by
  have h := Int.mul_le_mul_of_nonneg_left q (show 0≤C by omega)
  omega
theorem doubleParity (x y z w : Int) (h : x%2=y%2) (k : z%2=w%2) :
    x+y+z+w≠ -3 := by omega
theorem singleSource (a b c d : Int)
    (x : 2-a=b) (y : a≤1) (z : 2*b+c+d=0)
    (p : 0≤c) (q : 0≤d) : False := by omega
theorem noPair (a b : Nat) (h : a+b≥3) : ¬(a=1 ∧ b=0) := by omega
theorem fixedPolarization (k s : Int) (p : s=320*k) (x : -6≤s) (y : s≤6) :
    k=0 := by omega
theorem sign (x : Int) (pos : 0<x) (h : x≤2) : x=1 ∨ x=2 := by omega
#print axioms openCone
#print axioms sample
#print axioms rationalBound
#print axioms doubleParity
#print axioms singleSource
#print axioms noPair
#print axioms fixedPolarization
#print axioms sign
end Gate
