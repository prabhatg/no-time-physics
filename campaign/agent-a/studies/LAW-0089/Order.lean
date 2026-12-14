import Std
namespace Order
-- A calibration equivalence class. No function of these data can fit separated outcomes.
theorem obstruction {D : Type} (p : D → Int) (x y : D) (a b e : Int)
    (same : x=y) (split : a-b>2*e) (fit : a-p x ≤ e) : p y-b > e := by
  rw [same] at fit
  omega
-- Rounded-out enclosures, units 10^-6. Actual enclosures checked numerically.
theorem primary (a b : Int) (ha : 576180 ≤ a) (hb : b ≤ 495954) :
    a-b > 2*10000 := by omega
theorem secondary (a b : Int) (ha : 42378 ≤ a-b) : a-b>2*10000 := by omega
-- Comparison inversion is unique given strict monotonicity.
theorem invert {S R : Type} (C : S → R) (lt : S → S → Prop)
    (less : R → R → Prop) (irr : ∀ r, ¬ less r r)
    (total : ∀ x y, lt x y ∨ x=y ∨ lt y x)
    (mono : ∀ x y, lt x y → less (C y) (C x))
    (x y : S) (h : C x=C y) : x=y := by
  rcases total x y with l|e|g
  · have bad := mono x y l
    rw [h] at bad
    exact False.elim (irr _ bad)
  · exact e
  · have bad := mono y x g
    rw [h] at bad
    exact False.elim (irr _ bad)
-- A finite population of replicated pilot probabilities with integer numerators.
def cost (center : Int) (xs : List Int) : Int :=
  ((xs.map fun x => (x-center)*(x-center))).sum
theorem square_pos (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have a : 0 ≤ -x := by omega
    have b := Int.mul_nonneg a a
    simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using b
theorem positive (m : Int) (xs : List Int) : 0 ≤ cost m xs := by
  induction xs with
  | nil => simp [cost]
  | cons a xs h =>
    change 0 ≤ (a-m)*(a-m) + cost m xs
    exact Int.add_nonneg (square_pos _) h
theorem rigid (m : Int) (xs : List Int) (h : cost m xs=0) :
    ∀ x ∈ xs, x=m := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    change (a-m)*(a-m) + cost m xs = 0 at h
    have hn := positive m xs
    have hp := square_pos (a-m)
    have z : (a-m)*(a-m)=0 := by omega
    have eq : a=m := by
      rcases Int.mul_eq_zero.mp z with t|t <;> omega
    intro x hx
    rcases List.mem_cons.mp hx with e|e
    · exact e.trans eq
    · exact ih (by omega) x e
theorem mean_two (x y m : Int) (h : x+y=2*m) :
    x-m = -(y-m) := by omega
theorem exchange (p : Int) : p + (-p) = 0 := by omega
theorem kinetic (p : Int) : 2*(p*p)+p*p = 3*(p*p) := by omega
theorem charge (q store heat kin : Int)
    (h : store=4*q) (f : heat=4*q-kin) : store+heat+kin=8*q := by omega
theorem controller (incoming outflow work : Int)
    (h : work=outflow-incoming) : incoming+work=outflow := by omega
theorem loss (f m w : Int) (h : f+m=w) : 8*f+8*m=8*w := by omega
theorem scale (x y k : Nat) : k*x*(x+y)=x*(k*x+k*y) := by
  rw [← Nat.left_distrib, ← Nat.mul_assoc, Nat.mul_comm x k]
theorem first_order (a b c d : Int) (ha : 0≤a) (hb : 0≤b)
    (hc : 0≤c) (hd : 0≤d) (h : a+b+c+d=1_000_000) :
    a≤1_000_000 ∧ b≤1_000_000 ∧ c≤1_000_000 := by omega
theorem rod1 : (8:Nat)^2+4^2=80 ∧ (8-5)^2+4^2=25 := by decide
theorem rod2 : (1:Nat)^2+3^2=10 ∧ (5-1)^2+3^2=25 := by decide
end Order
