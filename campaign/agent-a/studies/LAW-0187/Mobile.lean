import Std
namespace Mobile
set_option maxHeartbeats 7000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Coordinates after multiplication by a phase and positive tilt.
def count : List (Int × Int) → Int
| [] => 0
| _ :: tail => 1 + count tail
def amplitude : List (Int × Int) → Int
| [] => 0
| p :: tail => p.1 + amplitude tail
def power : List (Int × Int) → Int
| [] => 0
| p :: tail => p.1*p.1 + p.2*p.2 + power tail

theorem rotated (x y a b : Int) :
    (a*x-b*y)*(a*x-b*y)+(b*x+a*y)*(b*x+a*y) =
    (a*a+b*b)*(x*x+y*y) := by poly

theorem sq (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have e : (-x)*(-x) = x*x := by poly
    rw [← e]
    exact Int.mul_nonneg (by omega) (by omega)

theorem centered (l : List (Int × Int)) (a b : Int) :
    0 ≤ a*a*power l - 2*a*b*amplitude l + count l*b*b := by
  induction l with
  | nil => simp [power, count, amplitude]
  | cons p t ih =>
    have h : a*a*power (p::t) - 2*a*b*amplitude (p::t) + count (p::t)*b*b =
        a*a*power t - 2*a*b*amplitude t + count t*b*b +
        (a*p.1-b)*(a*p.1-b) + (a*p.2)*(a*p.2) := by
      simp only [count, power, amplitude]
      poly
    rw [h]
    exact Int.add_nonneg (Int.add_nonneg ih (sq _)) (sq _)

theorem cauchy (l : List (Int × Int)) (hn : 0 < count l) :
    amplitude l * amplitude l ≤ count l * power l := by
  have h := centered l (count l) (amplitude l)
  have e : count l*count l*power l - 2*count l*amplitude l*amplitude l +
      count l*amplitude l*amplitude l =
      count l*(count l*power l - amplitude l*amplitude l) := by poly
  rw [e] at h
  apply Classical.byContradiction
  intro hbad
  have neg := Int.mul_neg_of_pos_of_neg hn (Int.sub_neg_of_lt (Int.lt_of_not_ge hbad))
  omega

theorem sharing (n j : Int) :
    2*(j*j+(n-j)*(n-j))=n*n+(2*j-n)*(2*j-n) := by poly

theorem oddCost (n j : Int) :
    1 ≤ (2*j-(2*n+1))*(2*j-(2*n+1)) := by
  let a := 2*j-(2*n+1)
  change 1 ≤ a*a
  by_cases h : 0 < a
  · exact Int.le_of_lt_add_one (by have := Int.mul_pos h h; omega)
  · have hh : 0 < -a := by unfold a at *; omega
    have e : (-a)*(-a) = a*a := by poly
    have := Int.mul_pos hh hh
    omega

-- Difference in slopes after clearing a common mass denominator.
theorem sandwich (P D : Int) (realAxis : P-D ≤ 0) (imagAxis : D-P ≤ 0) : P=D := by omega

-- Even finite-resolution envelope, with remainder bound r on each side.
theorem envelope (v gap r u : Int)
    (hp : -gap+v*u ≤ r) (hm : -gap-v*u ≤ r) :
    -(gap+r) ≤ v*u ∧ v*u ≤ gap+r := by omega

theorem transfer (a b c d : Int) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d)=(a*d-b*c)*(a*d-b*c) := by poly

theorem strictGapExample : -16+3*4 < (0:Int) ∧ -16-3*4 < (0:Int) := by decide

#check cauchy
#check oddCost
#check sandwich
#check envelope
end Mobile
