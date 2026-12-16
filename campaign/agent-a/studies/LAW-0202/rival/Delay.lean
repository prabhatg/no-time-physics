import Std
namespace Hidden

-- Abstract finite-speed transfer in a hidden path coordinate.
-- X can be a whole spatial wave function. The update at each depth is
-- determined by the triple of adjacent states and may depend on time.
variable {X : Type}
def near (f : Nat → X) (i : Nat) := (f (i-1), f i, f (i+1))
def Local (f : Nat → Nat → X) (z : X) : Prop :=
  (∀ i, i > 0 → f 0 i = z) ∧
  ∀ n i, near (f n) i = (z,z,z) → f (n+1) i = z

theorem reach (f : Nat → Nat → X) (z : X) (locality : Local f z)
    (n i : Nat) (far : n < i) : f n i = z := by
  induction n generalizing i with
  | zero => exact locality.1 i far
  | succ n ih =>
      apply locality.2
      unfold near
      rw [ih (i-1) (by omega), ih i (by omega), ih (i+1) (by omega)]

-- The two models may differ only on the diagonal at depths >= d.
def Match (f g : Nat → Nat → X) (d : Nat) (z : X) : Prop :=
  f 0 = g 0 ∧ ∀ n i, near (f n) i = near (g n) i →
    (i < d ∨ f n i = z) → f (n+1) i = g (n+1) i

theorem hidden (f g : Nat → Nat → X) (d : Nat) (z : X)
    (loc : Local f z) (m : Match f g d z)
    (n i : Nat) (early : n + i ≤ 2*d) : f n i = g n i := by
  induction n generalizing i with
  | zero => rw [m.1]
  | succ n ih =>
      apply m.2
      · unfold near
        rw [ih (i-1) (by omega), ih i (by omega), ih (i+1) (by omega)]
      · by_cases h : i < d
        · exact Or.inl h
        · exact Or.inr (reach f z loc n i (by omega))

theorem record (f g : Nat → Nat → X) (d : Nat) (z : X)
    (loc : Local f z) (m : Match f g d z)
    (n : Nat) (early : n ≤ 2*d) : f n 0 = g n 0 :=
  hidden f g d z loc m n 0 early

-- Two charged lines each move by at most one layer per transfer.
theorem returnCost (i j left right d : Nat) (a : i ≤ left)
    (b : j ≤ left) (c : i ≤ right) (e : j ≤ right)
    (hit : d ≤ i ∨ d ≤ j) : 2*d < left+1+right := by omega

-- u is the mean of the positive spatial deficit operator on the
-- state, v its second moment, w the sum of axis second moments.
-- N is the squared norm and values are on a common integer grid.
theorem positive (u v w N r : Int) (diag : 25*w ≤ 7*u)
    (square : 625*v-800*u+256*N ≥ 0)
    (lap : 25*r ≥ 13*N-25*u+25*v-25*w) : 625*r ≥ 69*N := by omega

#print axioms reach
#print axioms hidden
#print axioms record
#print axioms returnCost
#print axioms positive

-- Polynomial moment dual after clearing a common denominator.
-- The contribution of the selected band is at least H times its mass.
theorem band (base tail other H K w N : Int)
    (equal : base = tail + other) (upper : base ≤ K*N)
    (low : H*w ≤ tail) (rest : -(K*(N-w)) ≤ other) :
    (H+K)*w ≤ 2*(K*N) := by
  rw [Int.mul_sub] at rest
  rw [Int.add_mul]
  omega
#print axioms band
end Hidden
