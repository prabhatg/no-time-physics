import Std
namespace Coverage

-- Chiral visible fields in order Q u d L e N Hu Hd, with no conjugated legs.
-- Including mixed color and weak sums is unnecessary for this necessary test.
theorem lowDegree (q u d l e n a b : Nat)
    (degree : q + u + d + l + e + n + a + b ≤ 4)
    (baryon : (q:Int) - u - d = 3 ∨ (q:Int) - u - d = -3)
    (hyper : (q:Int) - 4*u + 2*d - 3*l + 6*e + 3*a - 3*b = 0)
    (bl : (q:Int) - u - d - 3*l + 3*e + 3*n = 0) :
    (q,u,d,l,e,n,a,b) = (3,0,0,1,0,0,0,0) ∨
    (q,u,d,l,e,n,a,b) = (0,2,1,0,1,0,0,0) ∨
    (q,u,d,l,e,n,a,b) = (0,1,2,0,0,1,0,0) := by
  simp only [Prod.mk.injEq]
  rcases baryon with h|h
  · left
    omega
  · right
    by_cases he : e = 0
    · right
      omega
    · left
      omega

-- ν Yukawa as a pointed injection from N space into the L-Hu bilinear space.
theorem forcedMix {N M : Type} (Y : N → M) (zeroN : N) (zeroM : M)
    (preservesZero : Y zeroN = zeroM)
    (rank : ∀ x y, Y x = Y y → x = y) (v : N) (nonzero : v ≠ zeroN) :
    Y v ≠ zeroM := by
  intro h
  exact nonzero (rank v zeroN (h.trans preservesZero.symm))

theorem dFlat {N D : Type} (normSq : N → D) (zeroN : N) (zeroD : D)
    (definite : ∀ x, x ≠ zeroN → normSq x ≠ zeroD)
    (v : N) (flat : normSq v = zeroD) : v = zeroN := by
  apply Classical.byContradiction
  intro h
  exact definite v h flat

-- Add the two source permissions and subtract the direct mass permission.
theorem singlePair (i j t a w p x y z : Int)
    (src : i+t-w = p*x) (dual : j+a-w = p*y) (direct : t+a-w = p*z) :
    i+j-w = p*(x+y-z) := by
  rw [Int.mul_sub, Int.mul_add, ← src, ← dual, ← direct]
  omega

#print axioms singlePair
#print axioms lowDegree
#print axioms forcedMix
#print axioms dFlat
end Coverage
