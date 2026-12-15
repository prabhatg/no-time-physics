import Std
namespace CausalMinor
variable {F : Type} [Zero F] [Add F] [Mul F]
def dot (a x : Nat → F) : Nat → F
 | 0 => 0
 | n+1 => dot a x n + a n * x n
structure Laws (F : Type) [Zero F] [Add F] [Mul F] : Prop where
 az : ∀ x : F, x + 0 = x
 za : ∀ x : F, 0 + x = x
 mz : ∀ x : F, x * 0 = 0
 zm : ∀ x : F, 0 * x = 0
 reg : ∀ x y : F, x ≠ 0 → x * y = 0 → y = 0
def Lower (n : Nat) (A : Nat → Nat → F) : Prop :=
 (∀ i, i < n → A i i ≠ 0) ∧
 (∀ i j, i < j → j < n → A i j = 0)

theorem dot_zero (h : Laws F) (n : Nat) (a x : Nat → F)
    (hx : ∀ i, i < n → x i = 0) : dot a x n = 0 := by
 induction n with
 | zero => rfl
 | succ n ih =>
    rw [dot, ih (fun i hi => hx i (by omega)),hx n (by omega),h.mz,h.az]

theorem trunc (h : Laws F) (n k : Nat) (a x : Nat → F) (hk : k ≤ n)
    (hz : ∀ j, k ≤ j → j < n → a j = 0) : dot a x n = dot a x k := by
 induction n with
 | zero => have : k = 0 := by omega
           rw [this]
 | succ n ih =>
    by_cases he : k = n+1
    · rw [he]
    · rw [dot, hz n (by omega) (by omega),h.zm,h.az]
      exact ih (by omega) (fun j hj hjn => hz j hj (by omega))

theorem triangular (h : Laws F) (n : Nat) (A : Nat → Nat → F)
    (x : Nat → F) (ht : Lower n A)
    (eq : ∀ i, i < n → dot (A i) x n = 0) : ∀ i, i < n → x i = 0 := by
 intro i
 induction i using Nat.strongRecOn with
 | ind i ih =>
   intro hi
   have e := eq i hi
   rw [trunc h n (i+1) (A i) x hi (fun j hj hjn => ht.2 i j hj hjn),
       dot, dot_zero h i (A i) x (fun j hj => ih j hj (by omega)),h.za] at e
   exact h.reg _ _ (ht.1 i hi) e

-- Reverse one row and one column enumeration independently.
theorem noKernel (h : Laws F) (n : Nat) (B C D : Nat → Nat → F)
    (x y : Nat → F) (hb : Lower n B) (hc : Lower n C)
    (top : ∀ i, i < n → dot (B i) y n = 0)
    (bottom : ∀ i, i < n → dot (C i) x n + dot (D i) y n = 0) :
    (∀ i, i < n → x i = 0) ∧ (∀ i, i < n → y i = 0) := by
 have hy := triangular h n B y hb top
 refine ⟨triangular h n C x hc ?_,hy⟩
 intro i hi
 have e := bottom i hi
 rw [dot_zero h n (D i) y hy,h.az] at e
 exact e

theorem deleted (r k lost : Nat) (h : 2*(r-lost) ≤ k) : 2*r ≤ k+2*lost := by omega
#print axioms noKernel
#print axioms deleted
end CausalMinor
