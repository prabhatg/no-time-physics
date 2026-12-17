import Std
namespace Positive

-- An abstract ordered expectation (specialized to integers for executable examples).
-- Conjugate transpose supplied by its defining pairing.
theorem sandwich {V : Type} (zero : V) (pair : V → V → Int)
    (M Madj K : V → V)
    (adj : ∀ x y, pair x (M y) = pair (Madj x) y)
    (inj : ∀ x, Madj x = zero → x = zero)
    (pos : ∀ y, y ≠ zero → 0 < pair y (K y))
    (x : V) (hx : x ≠ zero) : 0 < pair x (M (K (Madj x))) := by
  rw [adj]
  exact pos _ (fun h => hx (inj x h))

theorem project {V : Type} (zero : V) (pair : V → V → Int)
    (P T : V → V)
    (adj : ∀ x y, pair x (P y) = pair (P x) y)
    (pos : ∀ x, x ≠ zero → 0 < pair x (T x))
    (x : V) (hx : x ≠ zero) (phys : P x = x) : 0 < pair x (P (T (P x))) := by
  rw [adj, phys]; exact pos x hx

-- Summed integer Gauss law on any graph with conjugating edges.
def balance : List (Int × Bool) → Int
| [] => 0
| (n,flip)::tail => n + (if flip then n else -n) + balance tail

def seam : List (Int × Bool) → Int
| [] => 0
| (n,flip)::tail => (if flip then n else 0) + seam tail

theorem gauss (es : List (Int × Bool)) : balance es = 2 * seam es := by
  induction es with
  | nil => rfl
  | cons a l ih =>
    rcases a with ⟨n,b⟩
    cases b <;> simp only [balance,seam,ih] <;> simp <;> omega

theorem singleImpossible (es : List (Int × Bool)) : balance es ≠ 1 := by
  rw [gauss]; omega

theorem sourcePath (n : Nat) :
    balance ((1,true) :: List.replicate n (1,false)) = 2 := by
  have h : balance (List.replicate n (1,false)) = 0 := by
    induction n with
    | zero => rfl
    | succ k ih => simp [List.replicate_succ,balance,ih]
  simp [balance,h]

theorem wilsonNorm (w c : Int) (a : c ≤ 6*w) :
    11*w ≤ 41*w-5*c := by omega

theorem curvatureMatch (u v scale : Int) (h : 3*u+35*v=scale) :
    4*(u+9*v)=scale+u+v := by omega

-- Cleared integer quadratic difference-form test.
theorem balancedNegative : (1: Int)*1+3*(-1)+(-1)*(3*1+1*(-1)) < 0 := by decide

-- Negative stride from (3-i)^4 rotated by i, in units of 1/100.
theorem phaseRival (x y : Int) (imag : 7*x+24*y=0)
    (shift : (x=1 ∧ y=0) ∨ (x=0 ∧ y=1) ∨ (x= -1 ∧ y=0) ∨ (x=0 ∧ y= -1)) : False := by
  omega

-- Filtered moments of a negative ratio grow beyond any positive-measure
-- contraction, already at the level of the first difference.
theorem negRatio (k r : Int) (hk : 0 < k) (hr : 0 < r) : k < k*(1+r) := by
  have h := Int.mul_pos hk hr
  rw [Int.mul_add,Int.mul_one]; omega

#print axioms sandwich
#print axioms project
#print axioms singleImpossible
#print axioms sourcePath
end Positive
