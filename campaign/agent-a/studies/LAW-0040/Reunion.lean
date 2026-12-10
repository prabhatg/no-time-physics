import Std

namespace Reunion

/- LAW-0040. Only the support argument is formalized. Spins in the coupling
   rule are doubled natural numbers. The triangle/parity rule and nonzero
   weight of each listed sector are inputs. No density matrix, probability,
   detection efficiency, or dynamics of the magazines is derived here. -/

def couples (a b j : Nat) : Prop :=
  a ≤ b + j ∧ b ≤ a + j ∧ j ≤ a + b ∧ (a + b + j) % 2 = 0

theorem singlet (a b : Nat) : couples a b 0 ↔ a = b := by
  unfold couples
  omega

-- A has doubled spin 2*n. After sorting, B has k. A nonzero chance
-- of a single exchange also admits k-2 if k ≥ 2. No truncated subtraction.
def hit (exchange : Bool) (n k : Nat) : Prop :=
  ∃ b, (b = k ∨ (exchange = true ∧ b + 2 = k)) ∧ couples (2*n) b 0

theorem hit_iff (exchange : Bool) (n k : Nat) :
    hit exchange n k ↔ k = 2*n ∨ (exchange = true ∧ k = 2*n+2) := by
  constructor
  · rintro ⟨b, h, t⟩
    have e := (singlet _ _).mp t
    rcases h with h | ⟨x,h⟩
    · left; omega
    · exact Or.inr ⟨x, by omega⟩
  · intro h
    refine ⟨2*n, ?_, (singlet _ _).mpr rfl⟩
    rcases h with h | ⟨x,h⟩
    · exact Or.inl h.symm
    · exact Or.inr ⟨x, h.symm⟩

theorem ideal_iff (n k : Nat) : hit false n k ↔ k = 2*n := by
  simp [hit_iff]

-- Twice the signed reading A minus B. A single lost unit is the only
-- possible mismatch, and every such pair is actually in the support.
theorem swap_iff (n k : Nat) :
    hit true n k ↔ 2*(n : Int) - k = 0 ∨ 2*(n : Int) - k = -2 := by
  simp only [hit_iff, true_and]
  omega

def edge (exchange : Bool) (N n k : Nat) : Prop :=
  1 ≤ n ∧ n ≤ N ∧ 1 ≤ k ∧ k ≤ 2*N ∧ hit exchange n k

theorem diagonal (x : Bool) {N n : Nat} (lo : 1 ≤ n) (hi : n ≤ N) :
    edge x N n (2*n) :=
  ⟨lo, hi, by omega, by omega, (hit_iff _ _ _).mpr (Or.inl rfl)⟩

theorem neighbor {N n : Nat} (lo : 1 ≤ n) (hi : n+1 ≤ N) :
    edge true N n (2*(n+1)) :=
  ⟨lo, by omega, by omega, by omega,
    (hit_iff _ _ _).mpr (Or.inr ⟨rfl, by omega⟩)⟩

-- This characterizes which B vertices are actually observed in either
-- graph. In particular the odd vertices impose no agreement constraints.
theorem seen_B_iff (x : Bool) (N k : Nat) :
    (∃ n, edge x N n k) ↔ ∃ m, 1 ≤ m ∧ m ≤ N ∧ k = 2*m := by
  constructor
  · rintro ⟨n, lo, hi, _, cap, h⟩
    rcases (hit_iff _ _ _).mp h with e | ⟨_,e⟩
    · exact ⟨n, lo, hi, e⟩
    · exact ⟨n+1, by omega, by omega, by omega⟩
  · rintro ⟨m, lo, hi, rfl⟩
    exact ⟨m, diagonal x lo hi⟩

-- Local maps see only n and k respectively. Values in an arbitrary
-- common type V include every relabeling of the calibrated counts.
def agree {V : Type} (x : Bool) (N : Nat) (f g : Nat → V) : Prop :=
  ∀ n k, edge x N n k → f n = g k

theorem ideal_varying {N : Nat} (h : 2 ≤ N) :
    ∃ f g : Nat → Nat, agree false N f g ∧
      edge false N 1 2 ∧ edge false N 2 4 ∧ f 1 ≠ f 2 := by
  refine ⟨fun n => 2*n, id, ?_, diagonal false (by decide) (by omega),
      diagonal false (by decide) h, by decide⟩
  intro n k t
  exact ((ideal_iff _ _).mp t.2.2.2.2).symm

theorem swap_constant {V : Type} {N : Nat} (positive : 1 ≤ N)
    (f g : Nat → V) (a : agree true N f g) :
    ∃ c : V, (∀ n, 1 ≤ n → n ≤ N → f n = c) ∧
             (∀ k, (∃ n, edge true N n k) → g k = c) := by
  -- The two edges at B = 2*(n+1) propagate equality from n to n+1.
  have chain : ∀ n, 1 ≤ n → n ≤ N → f n = f 1 := by
    intro n
    induction n with
    | zero => intro lo; omega
    | succ i ih =>
      intro _ hi
      by_cases z : i = 0
      · subst i; rfl
      · have lo : 1 ≤ i := by omega
        exact (a _ _ (diagonal true (by omega) hi)).trans
          ((a _ _ (neighbor lo hi)).symm.trans (ih lo (by omega)))
  refine ⟨g 2, ?_, ?_⟩
  · intro n lo hi
    exact (chain n lo hi).trans (a _ _ (diagonal true (by decide) positive))
  · rintro k ⟨n, t⟩
    exact (a _ _ t).symm.trans ((chain n t.1 t.2.1).trans
      (a _ _ (diagonal true (by decide) positive)))

end Reunion
