import Std
namespace Reciprocal152

-- A z-independent discrepancy that vanishes above one root per base point is zero.
theorem rootDescent {A Z K : Type} [Zero K] (root : A → Z → Prop)
    (covers : ∀ a, ∃ z, root a z)
    (delta : A → Z → K)
    (constant : ∀ a z z', delta a z = delta a z')
    (atRoot : ∀ a z, root a z → delta a z = 0) :
    ∀ a z, delta a z = 0 := by
  intro a z
  obtain ⟨w,hw⟩ := covers a
  exact (constant a z w).trans (atRoot a w hw)

-- On the sixth locus the cleared identity reads (6z) X = 27 x² y⁴.
theorem nonzeroSlope {K : Type} [Zero K] [Mul K]
    (dom : ∀ a b : K, a ≠ 0 → b ≠ 0 → a*b ≠ 0)
    (mulZero : ∀ a : K, a*0 = 0)
    (k x y c slope : K)
    (hk : k ≠ 0) (hx : x ≠ 0) (hy : y ≠ 0)
    (identity : c*slope = k*(x*x)*((y*y)*(y*y))) :
    slope ≠ 0 := by
  have yy := dom y y hy hy
  have nz := dom _ _ (dom _ _ hk (dom _ _ hx hx)) (dom _ _ yy yy)
  intro h
  rw [h,mulZero] at identity
  exact nz identity.symm

#print axioms rootDescent
#print axioms nonzeroSlope
end Reciprocal152
