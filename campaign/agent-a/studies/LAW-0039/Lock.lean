import Std
namespace Contact

-- d is unwrapped discrepancy in twelfths, used by the proof only.
def field (d : Int) : Int :=
  let r := (d + 6) % 12 - 6
  r*r

def band (d : Int) : Prop := -4 ≤ d ∧ d ≤ 3

theorem preserved (d k qa qb : Int) (inside : band d)
    (a : qa ≤ 14) (b : qb ≤ 15)
    (step : k = 0 ∨ (k = 3 ∧ field (d+3) - field d ≤ qa) ∨
                       (k = -2 ∧ field (d-2) - field d ≤ qb)) :
    band (d+k) := by
  unfold band at *
  have cases : d = -4 ∨ d = -3 ∨ d = -2 ∨ d = -1 ∨ d = 0 ∨
      d = 1 ∨ d = 2 ∨ d = 3 := by omega
  rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    simp [field] at step <;> omega

theorem live (d qa qb : Int) (inside : band d) (a : 9 ≤ qa) (b : 4 ≤ qb) :
    field (d+3) - field d ≤ qa ∨ field (d-2) - field d ≤ qb := by
  unfold band at inside
  have cases : d = -4 ∨ d = -3 ∨ d = -2 ∨ d = -1 ∨ d = 0 ∨
      d = 1 ∨ d = 2 ∨ d = 3 := by omega
  rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    simp [field] <;> omega

inductive Reach (qa qb : Int) : Int → Prop where
  | init : Reach qa qb 0
  | next {d k : Int} : Reach qa qb d →
      (k = 0 ∨ (k = 3 ∧ field (d+3) - field d ≤ qa) ∨
        (k = -2 ∧ field (d-2) - field d ≤ qb)) → Reach qa qb (d+k)

theorem invariant {qa qb d : Int} (a : qa ≤ 14) (b : qb ≤ 15)
    (h : Reach qa qb d) : band d := by
  induction h with
  | init => unfold band; omega
  | next _ step ih => exact preserved _ _ _ _ ih a b step

theorem wholeTurns (x y qa qb : Int) (a : qa ≤ 14) (b : qb ≤ 15)
    (h : Reach qa qb (3*(4*x) - 2*(6*y))) : x = y := by
  have h' := invariant a b h
  unfold band at h'
  omega

-- For fixed shared preparation, every pair of independent continuations is possible.
theorem productAgreement {A B V : Type} (f : A → V) (g : B → V)
    (a0 : A) (b0 : B) (same : ∀ a b, f a = g b) :
    (∀ a, f a = f a0) ∧ (∀ b, g b = f a0) :=
  ⟨fun a => (same a b0).trans (same a0 b0).symm, fun b => (same a0 b).symm⟩

-- Equal tooth readings leave an integer winding difference unchanged under
-- any further identical accepted increments (including zero).
theorem unseenTurn (a b k : Int) (diff : b = a+6) :
    (b+k)%6 = (a+k)%6 ∧ b+k = (a+k)+6 := by omega
end Contact
