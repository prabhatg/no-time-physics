import Std
namespace Read188
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Centered coordinates multiplied by 6. A tip below both marks
-- has u² ≥ 4²+(4-y)² and u ≤ 6-y.
theorem strip (y : Int)
    (h : 16+(4-y)*(4-y) ≤ (6-y)*(6-y)) : y ≤ 1 := by
  have p : (6-y)*(6-y)-(16+(4-y)*(4-y))=4-4*y := by poly
  omega

-- Squaring the Euclidean triangle inequality for the augmented
-- vectors (4,c,p_x,p_z) and (4,b,-q_x,-q_z) gives the premise.
theorem edge (t r c b : Int) (p : 3 ≤ c) (q : 3 ≤ b)
    (h : 64+(c+b)*(c+b)+r ≤ t) :
    100 ≤ t-r-(c-b)*(c-b) := by
  have low : 3 * (3:Int) ≤ c*b := Int.mul_le_mul p q (by decide) (by omega)
  have e : (c+b)*(c+b)-(c-b)*(c-b)=4*(c*b) := by poly
  omega

-- Boundary equality. Attaining the infimum with tips at y=1 and |t|=5.
theorem witness : (4:Int)*4+(4-1)*(4-1)=5*5 ∧ (5:Int)+1=6 ∧
    (2*5:Int)*4=5*(2*4) := by decide

-- exp η = 2, multiply boosted coordinates by 4.
theorem boost (t x : Int) :
    (5*t+3*x)*(5*t+3*x)-(3*t+5*x)*(3*t+5*x)=16*(t*t-x*x) := by poly

-- Null-coordinate lens root.
theorem lens (u v z : Int) :
    (u-z)*(v-z)=u*v-(u+v)*z+z*z := by poly

-- Disjoint count categories determining fallback.
theorem fallback (k r m : Nat) (h : k+r+m=0) : k=0 ∧ r=0 := by omega

-- Uniform internal marks imply a strictly positive size report.
theorem internal (a b c : Nat) (h : a+b+2=c) : 2 ≤ c := by omega

-- Reversal leaves finite chain length invariant.
theorem dual {α : Type} (l : List α) : l.reverse.length=l.length := by simp

-- Relative square loss numerator on fallback.
theorem loss (n m : Int) : (n-m)*(n-m)=n*n-2*n*m+m*m := by poly

-- Constant weight on orientations. Observable imbalance reverses.
theorem reversal (a b w : Int) : w*(a-b)+w*(b-a)=0 := by poly
end Read188
