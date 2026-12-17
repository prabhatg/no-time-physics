import Std
namespace Window
-- Dimensionless integer reductions after clearing positive denominators.
def absolute : List Int → Int
  | [] => 0
  | x::xs => max x (-x) + absolute xs

theorem variance (xs : List Int) :
    absolute xs + xs.sum = 2 * (xs.map (fun x => max x 0)).sum := by
  induction xs with
  | nil => simp [absolute]
  | cons x xs ih =>
    simp only [absolute,List.map_cons,List.sum_cons]
    omega

theorem zeroTrace (xs : List Int) (h : xs.sum=0) :
    absolute xs = 2 * (xs.map (fun x => max x 0)).sum := by
  have := variance xs
  omega

-- Each diagonal entry of a Hermitian contraction in an eigenbasis lies in [-1,1].
-- Represent its numerator by a and scaled denominator by b.
def pairing : List (Int × Int) → Int
  | [] => 0
  | (x,a)::xs => x*a + pairing xs

theorem dual (b : Int) (l : List (Int × Int))
    (h : ∀ p ∈ l, -b ≤ p.2 ∧ p.2 ≤ b) :
    pairing l ≤ absolute (l.map Prod.fst) * b := by
  induction l with
  | nil => simp [pairing,absolute]
  | cons p ps ih =>
    obtain ⟨x,a⟩ := p
    have tail := ih (fun p hp => h p (List.mem_cons_of_mem _ hp))
    obtain ⟨lo,hi⟩ := h (x,a) (by simp)
    have k : x*a ≤ max x (-x)*b := by
      by_cases hx : 0 ≤ x
      · rw [show max x (-x) = x by omega]
        exact Int.mul_le_mul_of_nonneg_left hi hx
      · rw [show max x (-x) = -x by omega]
        have m := Int.mul_le_mul_of_nonneg_left (show -a ≤ b by omega)
          (show 0 ≤ -x by omega)
        rw [Int.neg_mul_neg] at m
        exact m
    simp only [pairing,List.map_cons,absolute,Int.add_mul]
    exact Int.add_le_add k tail

-- If a nonzero null test forces a linear lower bound, no finite
-- quadratic upper budget survives every sufficiently small step.
theorem cusp (a b k : Nat) (ha : 0<a) :
    ∃ d : Nat, k<d ∧ b<a*d := by
  let d := k+b+1
  have g := Nat.mul_le_mul_right d (show 1 ≤ a by omega)
  rw [Nat.one_mul] at g
  exact ⟨d,by omega,by omega⟩

-- For the single oscillating mode let v=2√CS, en=4H/ω,
-- hence en*v=2T. Strictly larger variance forces smaller energy.
theorem inverse (a b x y : Nat) (pos : 0<y) (higher : a<b)
    (fixed : a*x=b*y) : y<x := by
  apply Nat.lt_of_not_ge
  intro z
  have lo := Nat.mul_le_mul_left a z
  have hi := Nat.mul_lt_mul_of_pos_right higher pos
  omega

theorem stress :
    (420*(1:Int)-150*3 = -30) ∧ (420*(2:Int)-150 = 690) ∧
    (690:Int)=(-23)*(-30) := by decide

#print axioms variance
#print axioms dual
#print axioms cusp
#print axioms inverse
#print axioms stress
end Window
