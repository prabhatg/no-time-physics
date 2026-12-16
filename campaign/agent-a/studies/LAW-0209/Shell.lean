import Std
namespace Shell
-- Finite measures grouped by window, with all common factors cleared.
def total (f : α → Nat) (xs : List α) := (xs.map f).sum
theorem weighted (xs : List α) (w a b : α → Nat) (r s : Nat)
    (h : ∀ i ∈ xs, r*a i ≤ s*b i) :
    r*total (fun i => w i*a i) xs ≤ s*total (fun i => w i*b i) xs := by
  induction xs with
  | nil => simp [total]
  | cons i xs ih =>
    have e := Nat.mul_le_mul_left (w i) (h i (by simp))
    rw [Nat.mul_left_comm (w i) r, Nat.mul_left_comm (w i) s] at e
    have k := ih (fun j hj => h j (by simp [hj]))
    unfold total at *
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add e k

theorem cumulative (xs : List α) (count cost power : α → Nat)
    (row : ∀ i ∈ xs, count i ≤ cost i + power i) :
    total count xs ≤ total cost xs + total power xs := by
  induction xs with
  | nil => simp [total]
  | cons i xs ih =>
    have a := row i (by simp)
    have b := ih (fun j hj => row j (by simp [hj]))
    simp only [total,List.map_cons,List.sum_cons] at *
    omega

-- Charge and stress power count with logarithmic weights, b = bandwidth.
theorem infimum (n b r : Int)
    (charge : 2*n+3*b ≥ 2) (stress : 2*n+5*b+2*r < 3) :
    4*n>1+6*r := by omega
theorem marginal (p d : Int)
    (charge : 2*p≥3*d) (stress : 5*d>2*p+2) : 2*p>3 := by omega

-- On a finite block, uniformly large weighted readings force a large budget.
theorem floorBudget (xs : List α) (cost w : α → Nat) (p q cap : Nat)
    (h : ∀ i ∈ xs, p*w i ≤ q*cost i) (limit : total cost xs ≤ cap) :
    p*total w xs ≤ q*cap := by
  have e := weighted xs (fun _ => 1) w cost p q h
  simp only [Nat.one_mul] at e
  exact Nat.le_trans e (Nat.mul_le_mul_left q limit)
#print axioms weighted
#print axioms cumulative
#print axioms infimum
#print axioms marginal
#print axioms floorBudget
end Shell
