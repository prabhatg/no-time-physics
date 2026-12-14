import Std
namespace Higgs152
variable {K W : Type} [Zero K] [Mul K] [Add K]
-- The second row is f times the beta covector. The full lower space can
-- include lepton doublets. A putative light pair couples iff p and beta y live.
theorem missingCofactor
    (domain : ∀ a b : K, a ≠ 0 → b ≠ 0 → a*b ≠ 0)
    (mz : ∀ x : K, x*0=0) (zm : ∀ x : K, 0*x=0)
    (az : ∀ x : K, x+0=x)
    (r beta : W → K) (p u f : K) (y : W)
    (left : ∀ x, p*r x + u*(f*beta x)=0)
    (right : f*beta y=0) (up : p≠0) (down : beta y≠0) :
    ∀ x, r x=0 ∧ f*beta x=0 := by
  have hf : f=0 := by
    by_cases h : f=0
    · exact h
    · exact False.elim (domain f (beta y) h down right)
  intro x
  have h0 : f*beta x=0 := by rw [hf, zm]
  have h1 := left x
  rw [h0, mz, az] at h1
  refine ⟨?_, h0⟩
  by_cases h : r x=0
  · exact h
  · exact False.elim (domain p (r x) up h h1)

-- Given the absolute values in the vanishing SVD entry, use the heavy
-- mass >0 and the two-by-two unitary complement bound on g.
theorem overlap {R : Type} [LE R] [Mul R] [Zero R]
    (one : R) (mulOne : ∀ a : R, a*one=a)
    (mono : ∀ a b : R, 0 ≤ a → b ≤ one → a*b ≤ a*one)
    (l h pq g : R) (svd : h*pq=l*g)
    (positive : 0 ≤ l) (bounded : g ≤ one) : h*pq ≤ l := by
  rw [svd]
  have b := mono l g positive bounded
  rw [mulOne] at b
  exact b
#print axioms missingCofactor
#print axioms overlap
end Higgs152
