import Std
namespace Causality
theorem foldPair (x y : Int) : (x+y)*(1+x*y) = x + y + x*y*x + x*y*y := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_one]
  simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

-- a pointwise majorant certificate propagates through positive summation
theorem envelope (xs : List Int) (f g weight : Int → Int)
    (h : ∀ x, f x ≤ g x) (p : ∀ x, 0 ≤ weight x) :
    (xs.map (fun x => weight x * f x)).sum ≤
      (xs.map (fun x => weight x * g x)).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left (h x) (p x)) ih

theorem bands (a b : Int) (h : a ≥ 211250) (p : b ≤ 255881) :
    b-a < 2*44800 := by omega
#print axioms envelope
#print axioms foldPair
#print axioms bands
end Causality
