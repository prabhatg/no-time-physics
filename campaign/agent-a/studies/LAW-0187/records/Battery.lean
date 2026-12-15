import Std

namespace Record

theorem shellConserved (e f y : Int) : f + (y-(f-e)) = e+y := by omega

theorem mobile (q r : Int) :
    -q+q=0 ∧ (r+q=r-q → q=0) := by omega

theorem survival (r s t : Int) (h₁ : 0 ≤ t) (h₂ : t ≤ s)
    (h₃ : s ≤ r) (h₄ : r-t ≤ 1-s) :
    0 ≤ r+s-t ∧ r+s-t ≤ 1 ∧ (r+s-t)+t=r+s := by omega

theorem thermalMatched (p up down : Int) :
    p*(up-down) + p*down = p*up := by
  rw [Int.mul_sub]; omega

theorem rejectCost (low high gap weight : Int) (hp : high ≤ low)
    (h : 0 ≤ gap) (w : 0 ≤ weight) : 0 ≤ (low-high)*gap*weight :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) h) w

-- R is the measured swap sign acting on the Hilbert space.
theorem erase {X : Type} (S R K : X → X) (x : X)
    (s : ∀ y, S (S y) = y) (r : ∀ y, R (R y) = y)
    (k : ∀ y, K (R y) = R (K y)) (e : S x = R x) :
    R (S (S (K (S x)))) = K x := by rw [s,e,k,r]

theorem allTrials (p d f l : Int) :
    (p+d)+(p-d)+(p+d)+(p-d)+4*f+4*l=4*(p+f+l) := by omega

theorem chargeFourier (x y : Int) : 0 ≤ x*x+y*y := by
  have hx : 0 ≤ x*x := by
    by_cases h : 0 ≤ x
    · exact Int.mul_nonneg h h
    · have t := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at t
      exact t
  have hy : 0 ≤ y*y := by
    by_cases h : 0 ≤ y
    · exact Int.mul_nonneg h h
    · have t := Int.mul_nonneg (show 0 ≤ -y by omega) (show 0 ≤ -y by omega)
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at t
      exact t
  omega
#print axioms erase
#print axioms chargeFourier
#print axioms rejectCost

end Record
