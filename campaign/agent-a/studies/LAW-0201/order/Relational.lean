import Std
namespace Relational

-- If the record operator intertwines the energy action, waiting is unobservable.
theorem stationary {V C : Type} (B : V → V → C) (u m : V → V)
    (unit : ∀ x y, B (u x) (u y) = B x y)
    (comm : ∀ x, m (u x) = u (m x)) (x : V) :
    B (u x) (m (u x)) = B x (m x) := by rw [comm, unit]

-- Equal total energies leave only a relative lapse.
theorem relative (a b x y e : Int) :
    a*x+b*(e-x)-(a*y+b*(e-y))=(a-b)*(x-y) := by
  simp only [Int.mul_sub, Int.sub_mul]
  omega

-- The unknown common phase delay is unidentifiable given only relative probabilities.
theorem aliasing (a b t : Int) : (a+t)-(b+t)=a-b := by omega

-- Reciprocal states admit an unambiguous map if the residual Gram is positive.
-- The pairwise estimate that absorbs the off-diagonal in the row budgets.
theorem absorb (x y p : Int) (h : 0 ≤ p) :
    p*(x*y+y*x) ≤ p*(x*x+y*y) := by
  have e : x*y+y*x ≤ x*x+y*y := by
    have t : 0 ≤ (x-y)*(x-y) := by
      by_cases q : 0 ≤ x-y
      · exact Int.mul_nonneg q q
      · have w := Int.mul_nonneg (show 0 ≤ -(x-y) by omega) (show 0 ≤ -(x-y) by omega)
        simpa only [Int.neg_mul_neg] using w
    simp only [Int.mul_sub, Int.sub_mul] at t
    omega
  exact Int.mul_le_mul_of_nonneg_left e h

-- A two-site cell gives a Cartesian-product (Chebyshev) packing test.
theorem cell (a b i : Int)
   (h1 : 2*i ≤ a) (h2 : a < 2*i+2)
   (h3 : 2*i ≤ b) (h4 : b < 2*i+2) :
   a-b= -1 ∨ a-b=0 ∨ a-b=1 := by omega

-- Inductive cardinality inequality given a distinct cell for every element.
theorem pack {V C : Type} [DecidableEq C] (l : List V) (boxes : List C) (f : V → C)
    (distinct : (l.map f).Nodup)
    (within : ∀ x ∈ l, f x ∈ boxes) : l.length ≤ boxes.length := by
  induction l generalizing boxes with
  | nil => simp
  | cons x xs ih =>
    have hx := within x (by simp)
    obtain ⟨a,b,e⟩ := List.append_of_mem hx
    subst boxes
    have d := List.nodup_cons.mp distinct
    have r := ih (a++b) d.2 (by
      intro y hy
      have t:= within y (by simp [hy])
      have u : f y ≠ f x := by
        intro he
        exact d.1 (List.mem_map.mpr ⟨y,hy,he⟩)
      simpa [u] using t)
    simp at r ⊢
    omega
#print axioms stationary
#print axioms relative
#print axioms aliasing
#print axioms absorb
#print axioms cell
#print axioms pack
end Relational
