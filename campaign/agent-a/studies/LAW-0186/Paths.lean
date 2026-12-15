import Std
namespace Paths
theorem arithmetic (a b : Int) :
    (a+b)*(a+b)-4*(a*b)=(a-b)*(a-b) := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_comm b a]
  omega
theorem obstruction (a b : Int) (h : a ≠ b) :
    4*(a*b) < (a+b)*(a+b) := by
  have p : 0 < (a-b)*(a-b) := by
    by_cases h' : 0 < a-b
    · exact Int.mul_pos h' h'
    · have k : 0 < -(a-b) := by omega
      have g := Int.mul_pos k k
      rw [Int.neg_mul_neg] at g
      exact g
  have d := arithmetic a b
  omega
theorem flatOne (a b c d : Int) (p : c=a+b) (q : d=a-b) :
    c+d=2*a := by omega
theorem scale (a b : Int) : a*b=b*a := Int.mul_comm a b

-- A finite sum of outer products, evaluated on an arbitrary real-test analogue over integers.
def squareSum (x : List Int) : Int := (x.map (fun a => a*a)).sum
theorem positive (x : List Int) : 0 ≤ squareSum x := by
  induction x with
  | nil => simp [squareSum]
  | cons a xs h =>
    have g : 0 ≤ a*a := by
      by_cases y : 0 ≤ a
      · exact Int.mul_nonneg y y
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    change 0 ≤ (a*a) + squareSum xs
    exact Int.add_nonneg g h
end Paths
