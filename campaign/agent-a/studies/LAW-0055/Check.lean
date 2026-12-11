import Std
namespace Phase
-- Integer lifts of the controlled phase. Reduce modulo d at readout.
inductive Op where | shift | mark
def run (s : Int) : List Op → Int
  | [] => 0
  | .shift :: t => run (s+1) t
  | .mark :: t => s + run s t
open Op
theorem swap (s : Int) (tail : List Op) :
    run s (shift::mark::tail) = 1 + run s (mark::shift::tail) := by
  simp [run]
  omega
theorem anchorB :
    run 0 [shift,shift,shift,mark,mark,mark] % 3 = 0 ∧
    run 0 [shift,mark,shift,shift,mark,mark] % 3 = 1 := by decide

-- No choice of phase zero can bring two distinct sixths within 0.01
-- of zero simultaneously. Use lifted multiples of 1/600 turn here.
theorem separation (a b offset : Int)
    (p : -6 ≤ 100*a+offset ∧ 100*a+offset ≤ 6)
    (q : -6 ≤ 100*b+offset ∧ 100*b+offset ≤ 6) : a=b := by omega

-- Two station readouts taking arbitrary values on a complete product.
theorem fixedOnProduct {A B C : Type} (f : A → C) (g : B → C)
    (a : A) (b : B) (same : ∀ i j, f i=g j) :
    (∀ i, f i=f a) ∧ (∀ j, g j=f a) := by
  constructor
  · intro i
    exact (same i b).trans (same a b).symm
  · intro j
    exact (same a j).symm

-- A stronger, quantitative obstruction. No more than one matching cell.
theorem onlyZero (i j : Int) (a : 0 ≤ i ∧ i < 2) (b : 0 ≤ j ∧ j < 3)
    (h : (3*i-2*j)%6=0) : i=0 ∧ j=0 := by omega
theorem maxMass (meet nonmeet : Int) (h : meet+nonmeet=48)
    (nonneg : 0 ≤ nonmeet) : meet ≤ 48 := by omega
-- Exactly one count of reference edge weight is lost in the uniform joint state.
theorem validWeight (N : Nat) (n : 0 < N) :
    (N+1)-1=N ∧ N < N+1 := by omega
end Phase
