import Std
namespace Patch

-- m S is the mass avoiding S. bad i S also requires event i.
-- T deletes at most q neighbors. The abstract hypotheses are
-- independence on the remaining indices and the union bound,
-- taking j with maximal excluded mass. Exact common denominators.
theorem localLemma (q : Nat)
    (m : List Nat → Nat) (bad : Nat → List Nat → Nat)
    (split : ∀ i S, 4*q*bad i S ≤ m S ∨
      ∃ (j : Nat) (T : List Nat), T.length < S.length ∧ 4*q*bad i S ≤ m T ∧
        m T ≤ m S+q*bad j T) :
    ∀ (n : Nat) (i : Nat) (S : List Nat), S.length ≤ n →
      2*q*bad i S ≤ m S := by
  intro n
  induction n with
  | zero =>
    intro i S h
    rcases split i S with a | ⟨j,T,t,_,_⟩
    · rw [Nat.mul_assoc] at a ⊢
      omega
    · omega
  | succ n ih =>
    intro i S h
    rcases split i S with a | ⟨j,T,t,u,v⟩
    · rw [Nat.mul_assoc] at a ⊢
      omega
    · have p := ih j T (by omega)
      rw [Nat.mul_assoc] at u p ⊢
      omega

theorem survives (q : Nat) (pos : 0 < q)
    (m : List Nat → Nat) (bad : Nat → List Nat → Nat)
    (init : 0 < m []) (step : ∀ i S, m S = m (i::S) + bad i S)
    (low : ∀ i S, 2*q*bad i S ≤ m S)
    (S : List Nat) : 0 < m S := by
  induction S with
  | nil => exact init
  | cons i S ih =>
    have a := step i S
    have b := low i S
    have c := Nat.mul_le_mul_right (bad i S) (show 2 ≤ 2*q by omega)
    omega

theorem rotation (l : List Int) (unit : l.sum=1) : ∃ x ∈ l, x ≠ 0 := by
  induction l with
  | nil => simp at unit
  | cons x l ih =>
    by_cases hx : x=0
    · simp [hx] at unit
      obtain ⟨y,h,k⟩ := ih unit
      exact ⟨y, List.mem_cons_of_mem _ h,k⟩
    · exact ⟨x,by simp,hx⟩

theorem cuts (r s b u v : Nat) (sep : r+b+2 ≤ s)
    (x : u ≤ 2*r+1) (y : 2*s ≤ v) : u+2*b+2 < v := by omega

theorem budget (n bad cost : Nat) (x : 800*bad≤cost)
    (y : cost≤400*n) : n≤2*(n-bad) := by omega

#print axioms localLemma
#print axioms survives
#print axioms rotation
#print axioms cuts
#print axioms budget
end Patch
