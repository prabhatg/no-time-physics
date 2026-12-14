import Std
namespace Kinetic
theorem active (d : Int) (h : d-1 ≥ 0) : d > 0 := by omega
theorem fluxSeparator (coord extra : Int) (a : coord ≥ 0) (b : extra > 0) :
    coord+extra ≠ 0 := by omega
theorem bounded (x z p : Int) (a : x-4*p=1) (b : x+z-2*p=3)
    (c : z ≥ 0) : p ≤ 1 := by omega
theorem hidden (u v w : Int) (h : 3*(u-v)=w) (p : v>0) : w<3*u := by omega
theorem mixed (u n : Int) (a : u>0) (b : n≥0) : u+n≠0 := by omega
theorem rankBound (n d : Nat) (a : d≤2*(n-1)) (b : 4≤d) : 3≤n := by omega
theorem stable (k n : Int) : 0<2*k ∧ 0<4*n-2*k ↔ 0<k ∧ k<2*n := by omega
theorem areaFactors : 2*32=8^2 ∧ 2*81=2*9^2 ∧ 2*2592=(8*9)^2 := by decide +kernel
#print axioms active
#print axioms fluxSeparator
#print axioms bounded
#print axioms hidden
#print axioms mixed
#print axioms rankBound
#print axioms stable
#print axioms areaFactors
end Kinetic
