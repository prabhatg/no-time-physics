import Std
namespace Center

-- Coefficients in basis (1, omega), omega² = -1 - omega.
def rot (p : Int × Int) : Int × Int := (-p.2, p.1-p.2)

theorem third (x y : Int) : rot (rot (rot (x,y))) = (x,y) := by
  simp [rot]
  omega

theorem one (x y : Int) (h : rot (x,y) = (x,y)) :
    x = 0 ∧ y = 0 := by
  simp [rot] at h
  omega

theorem two (x y : Int) (h : rot (rot (x,y)) = (x,y)) :
    x = 0 ∧ y = 0 := by
  simp [rot] at h
  omega

theorem action (p q r s z : Int) :
    (p+z)+(q+z)-(r+z)-(s+z) = p+q-r-s := by omega

theorem path (a b c d e z : Int) :
    (a+z)+(b+z)-(c+z)-(d+z)-(e+z) = a+b-c-d-e-z := by omega

theorem seam (perimeter shared : Nat) (small : shared ≤ 2)
    (ok : shared ≤ perimeter) :
    (perimeter-shared) + (4-shared) + 2*shared = perimeter+4 := by omega

theorem centerFit (n d : Int) :
    (d+2*n)-(d-n) = 3*n ∧ (d+2*n)+2*(d-n) = 3*d := by omega

#print axioms third
#print axioms one
#print axioms two
#print axioms action
#print axioms path
#print axioms seam
#print axioms centerFit
end Center
