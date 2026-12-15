import Std
namespace ScalarTail

-- Weighted Young bound per child-parent edge, after clearing denominator.
theorem schurEdge (D f x y : Int) :
    2*D*f*x*y ≤ D*D*y*y + f*f*x*x := by
  have h : D*D*y*y + f*f*x*x - 2*D*f*x*y =
      (D*y-f*x)*(D*y-f*x) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_neg,
      Int.neg_mul, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    <;> simp only [← Int.mul_assoc] <;> omega
  have hp : 0 ≤ (D*y-f*x)*(D*y-f*x) := by
    by_cases hy : 0 ≤ D*y-f*x
    · exact Int.mul_nonneg hy hy
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  omega

-- Each triple (child diagonal, parent shift, hopping term) is in common units.
def credit (xs : List (Int × Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (a,b,c)::ys => a+b-c+credit ys

theorem sumEdges (xs : List (Int × Int × Int))
    (h : ∀ t ∈ xs, t.2.2 ≤ t.1+t.2.1) : 0 ≤ credit xs := by
  induction xs with
  | nil => simp [credit]
  | cons t ts ih =>
    obtain ⟨a,b,c⟩ := t
    have hc : c ≤ a+b := h (a,b,c) (by simp)
    have ht := ih (fun t hh => h t (by simp [hh]))
    simp only [credit]
    omega

-- Shifted principal block plus every nonnegative Schur credit.
theorem fullLower (base extra : Int) (xs : List (Int × Int × Int))
    (hb : 0 ≤ base) (he : 0 ≤ extra)
    (h : ∀ t ∈ xs, t.2.2 ≤ t.1+t.2.1) :
    0 ≤ base+extra+credit xs := by
  have hx := sumEdges xs h
  omega

#print axioms schurEdge
#print axioms sumEdges
#print axioms fullLower
end ScalarTail

namespace AllPhotons
-- n ≥ 25 and charge count m in {1,2}. Uniform envelope in unit energies.
theorem tail (n m E loss : Int) (hn : 25 ≤ n) (hm : m = 1 ∨ m = 2)
    (hE : E ≤ 6) (hl : loss ≤ 8) :
    0 < n+m-E-loss ∧ m*m*n ≤ 8*(n+m-E-loss) := by
  rcases hm with rfl|rfl <;> simp <;> omega
-- The two diagonal allowances add to the child energy after summation.
theorem budget (m n d p w : Int) :
    m*n*d + n*m*p + m*n*w = m*n*(d+p+w) := by
  simp only [Int.mul_add]
  rw [Int.mul_comm n m]

theorem diffSquares (x y : Int) :
    (x-y)*(x+y) = x*x-y*y := by
  simp only [Int.sub_mul,Int.mul_add]
  rw [Int.mul_comm y x]
  omega

-- Relativistic energy gap at common momentum. x,y are rest energies.
theorem kinetic (x y u v : Int) (h : y ≤ x)
    (dominates : x+y ≤ u+v) (pos : 0 < u+v)
    (shell : u*u-x*x = v*v-y*y) : u-v ≤ x-y := by
  have eq : (u-v)*(u+v) = (x-y)*(x+y) := by
    rw [diffSquares,diffSquares]
    omega
  have le := Int.mul_le_mul_of_nonneg_left dominates (show 0 ≤ x-y by omega)
  by_cases lt : x-y < u-v
  · have bad := Int.mul_lt_mul_of_pos_right lt pos
    omega
  · omega

theorem noMass (x y u v moving : Int) (h : y ≤ x)
    (dominates : x+y ≤ u+v) (pos : 0 < u+v)
    (shell : u*u-x*x = v*v-y*y) (fail : 101*(x-y) < 100*moving) :
    101*(u-v) < 100*moving := by
  have k := kinetic x y u v h dominates pos shell
  omega

theorem vacuumFlip (p q d : Int) (h : 58*(p+q) ≤ 100*p)
    (hd : 0 ≤ d) : 16*(p+q)*d ≤ 100*(p-q)*d := by
  have a : 16*(p+q) ≤ 100*(p-q) := by omega
  exact Int.mul_le_mul_of_nonneg_right a hd

#print axioms tail
#print axioms budget
#print axioms diffSquares
#print axioms kinetic
#print axioms noMass
#print axioms vacuumFlip
end AllPhotons

namespace PairCreation
-- With n+1=8 t², h>=1/2, the pair creation edge is at least
-- 4 t³ and the diagonal average is below 40 t² because d_g,d_e<1.
theorem runaway (B : Int) (hB : 0 ≤ B) :
    ∃ t : Int, 0 < t ∧ 40*(t*t) - (4*t)*(t*t) < -B := by
  let t := B+11
  have ht : t=B+11 := rfl
  have hx := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega) (show 0 ≤ t by omega)
  have hy := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t*t by omega) (show 0 ≤ 4*t-40 by omega)
  simp only [Int.sub_mul,Int.mul_one] at hy
  exact ⟨t,by omega, by omega⟩
#print axioms runaway
end PairCreation
