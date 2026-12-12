import Std
namespace Moments
-- A product of density entries has frequency equal to the sum of the signed gaps.
def Gap (x : Int) : Prop := x = 0 ∨ x = 2 ∨ x = -2 ∨ x = 3 ∨ x = -3
theorem oneBound {a : Int} (ha : Gap a) : -3 ≤ a ∧ a ≤ 3 := by
  unfold Gap at ha
  omega
theorem pairBound {a b : Int} (ha : Gap a) (hb : Gap b) :
    -6 ≤ a+b ∧ a+b ≤ 6 := by
  have := oneBound ha
  have h := oneBound hb
  omega
theorem twoBlind {a b : Int} (ha : Gap a) (hb : Gap b) (k : Int)
    (h : a+b = 9*k) : k = 0 := by
  have := pairBound ha hb
  omega
-- Arbitrary complex moments can be represented by values in an arbitrary type.
theorem pairIndistinguishable {α : Type} (f g : Int → α)
    (zero : f 0 = g 0)
    (vanish : ∀ n : Int, (∀ k : Int, n ≠ 9*k) → f n = g n)
    {a b : Int} (ha : Gap a) (hb : Gap b) : f (a+b) = g (a+b) := by
  by_cases eq : a+b=0
  · rw [eq]; exact zero
  apply vanish
  intro k h
  have hk := twoBlind ha hb k h
  omega
theorem threeNecessary {a b c : Int} (ha : Gap a) (hb : Gap b) (hc : Gap c)
    (e : a+b+c=9) : a=3 ∧ b=3 ∧ c=3 := by
  have x := oneBound ha
  have y := oneBound hb
  have z := oneBound hc
  omega
theorem reaches : Gap 3 ∧ (3+3+3 : Int)=9 := by
  exact ⟨Or.inr (Or.inr (Or.inr (Or.inl rfl))), rfl⟩
theorem firstMoment : Gap (-2) ∧ Gap 3 ∧ (-2+3 : Int)=1 := by
  unfold Gap
  omega
theorem noSingle (a : Int) (h : Gap a) : a≠1 := by
  unfold Gap at h
  omega
theorem rootAlias (k : Int) : 9*k % 8 = k % 8 := by omega
theorem oddChallenge (k : Int) : (9*(2*k+1) - (2*k+1)) % 16 = 8 := by omega
theorem noOnePrediction (y : Int) (h : 100-y ≤ 1) (k : y-(-28) ≤ 1) : False := by omega
theorem covarianceError (xx xy yx yy e : Int)
    (a : -e ≤ xx ∧ xx ≤ e) (b : -e ≤ xy ∧ xy ≤ e)
    (c : -e ≤ yx ∧ yx ≤ e) (d : -e ≤ yy ∧ yy ≤ e) :
    -2*e ≤ xx+yy ∧ xx+yy ≤ 2*e ∧ -2*e ≤ xy-yx ∧ xy-yx ≤ 2*e := by omega
theorem involutionSigns (a b : Int) : (-a)*(-b)=a*b := by
  simp only [Int.neg_mul,Int.mul_neg,Int.neg_neg]
theorem mixedBias : (64000 : Nat) - 64 * 9^3 = 17344 := by decide
theorem balancedSwitch (k : Int) : 16*k+(-16*k)=0 := by omega
end Moments
namespace Moments
theorem support (xs : List Int) (h : ∀ x ∈ xs, Gap x) :
    -3*(xs.length : Int) ≤ xs.sum ∧ xs.sum ≤ 3*(xs.length : Int) := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := oneBound (h x (by simp))
    have rest := ih (by intro y hy; exact h y (List.mem_cons_of_mem x hy))
    simp only [List.length_cons, List.sum_cons, Int.natCast_add, Int.natCast_one]
    omega
theorem ninthLower (xs : List Int) (h : ∀ x ∈ xs, Gap x) (hit : xs.sum = 9) :
    3 ≤ xs.length := by
  have := support xs h
  omega
-- Any linear readout of identical entries remains identical.
theorem sameReadout {α β : Type} (f g : Int → α)
    (zero : f 0 = g 0)
    (vanish : ∀ n : Int, (∀ k : Int, n ≠ 9*k) → f n = g n)
    (measure : ((a : Int) → Gap a → (b : Int) → Gap b → α) → β) :
    measure (fun a _ b _ => f (a+b)) = measure (fun a _ b _ => g (a+b)) := by
  apply congrArg measure
  funext a ha b hb
  exact pairIndistinguishable f g zero vanish ha hb
end Moments
