import Std
namespace Transfer

-- Pairwise cancellation, clearing the product of denominators 2xy(x+y).
theorem gaugeSea (x y : Int) :
    ((y*y-x*x)*y+(x*x-y*y)*x)*(x+y)=(y*y-x*x)*(y*y-x*x) := by
  have aux : (y*y-x*x)*y+(x*x-y*y)*x=(y*y-x*x)*(y-x) := by
    rw [Int.mul_sub (y*y-x*x), ← Int.neg_sub (y*y) (x*x), Int.neg_mul]
    omega
  have fac : (y-x)*(x+y)=y*y-x*x := by
    simp only [Int.sub_mul,Int.mul_add,Int.mul_comm y x]
    omega
  rw [aux,Int.mul_assoc,fac]

-- With static cancellation, the surviving Euclidean coefficient multiplies ν².
theorem residual (c r u : Nat) : c*(r+u)-c*r=c*u := by
  rw [Nat.mul_add]
  omega

-- Second minor of the reflected two-mode current covariance.
theorem gram (a b u v : Int) :
   (a*a+b*b)*(u*u+v*v)-(a*u+b*v)*(a*u+b*v)=(a*v-b*u)*(a*v-b*u) := by
  simp only [Int.mul_add,Int.mul_sub,Int.add_mul,Int.sub_mul,Int.mul_assoc,
    Int.mul_left_comm,Int.mul_comm]
  omega

-- Per mode, occupation cannot lower the rest-scale lower bound.
theorem floor (states : List (Nat × Nat)) (tick : Nat)
    (bound : ∀ x ∈ states, tick ≤ x.1) :
    tick * (states.map (fun z => z.2+1)).sum ≤
    (states.map (fun z => z.1 * (z.2+1))).sum := by
  induction states with
  | nil => simp
  | cons s l ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add tick (s.2+1)]
    apply Nat.add_le_add
    · apply Nat.mul_le_mul_right
      exact bound s (by simp)
    · exact ih (fun x h => bound x (by simp [h]))

-- Common finite normalization cannot manufacture a magnetic term.
theorem noCone (z n c : Nat) (hz : 0 < z) (hn : 0 < n) (hc : 0 < c) :
    n*z*c*c ≠ n*0 := by
  rw [Nat.mul_zero]
  exact Nat.ne_of_gt (Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn hz) hc) hc)

#print axioms gaugeSea
#print axioms residual
#print axioms gram
#print axioms floor
#print axioms noCone
end Transfer
