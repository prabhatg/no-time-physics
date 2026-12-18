import Mathlib.Data.Int.Basic
namespace Saturation

-- c,d count centered V,R; x,y,z count old V, old R with and without a center f.
theorem account (c d x y z h n : ℕ)
    (sat : 4*c+2*d+7*x+3*y+4*z+2*h = 8*n) :
    4*(c+x)+2*(d+y+z)+(3*x+y+2*z+2*h)=8*n := by omega

theorem onlyCenters (c d x y z h n : ℕ)
    (sat : 4*c+2*d+7*x+3*y+4*z+2*h = 8*n)
    (top : 4*(c+x)+2*(d+y+z)=8*n) : x=0 ∧ y=0 ∧ z=0 ∧ h=0 := by omega

theorem centerStates (c d : ℕ) (capacity : 4*c+2*d≤8)
    (even : (c+d)%2=0) :
    (c=0 ∧ (d=0 ∨ d=2 ∨ d=4)) ∨ (c=2 ∧ d=0) ∨ (c=1 ∧ d=1) := by
  by_cases h : c=0
  · left
    exact ⟨h, by omega⟩
  · right
    by_cases g : c=1
    · exact Or.inr ⟨g, by omega⟩
    left
    exact ⟨by omega, by omega⟩

theorem evenVolumeSubset (u r n : ℕ) (top : 4*u + 2*r = 8*n) (hr : r%2=0)
    (hall : (u+r)%2=0) :
    r%4=0 ∧ r/4+u/2=n := by omega

theorem nextPower (v r n : ℕ) (even : r%2=0)
    (below : 4*v+2*r < 8*n) : 4*v+2*r+4 ≤ 8*n := by omega

theorem signedWitness (a b : ℤ) (_h : 0 ≤ a) (j : 0 ≤ b) (nz : 0 < a+b) :
    -60*a-30*b+51*a < 0 := by omega

#print axioms account
#print axioms onlyCenters
#print axioms centerStates
#print axioms evenVolumeSubset
#print axioms nextPower
#print axioms signedWitness
end Saturation
