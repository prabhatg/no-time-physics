import Std
namespace Thermal
set_option maxHeartbeats 9000000
-- Same integer normalizer as LAW-0190/Pair.lean
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem square (x : Int) : 0 ≤ x*x := by
  rcases Int.le_total 0 x with h|h
  · exact Int.mul_nonneg h h
  · have w := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
    rw [Int.neg_mul_neg] at w
    exact w

-- Physical weights proportional to w*x^2. Multiply the excess speed squared
-- by y (mean energy). Time and energies are expressed in compatible units.
def excess (x y t : Int) := y*y*y+t*y*y*x*(y-x)-y*x*x
def shift (x y : Int) := x*x*(y-x)
theorem tangent (x y t : Int) :
    excess x y t - (2+t*y)*shift x y = (x-y)*(x-y)*(2*x+y+t*x*y) := by
  unfold excess shift
  poly

structure Atom where
  x : Int
  w : Int
  hx : 0 < x
  hw : 0 ≤ w

def score (y t : Int) : List Atom → Int
  | [] => 0
  | a::s => a.w * excess a.x y t + score y t s
def balance (y : Int) : List Atom → Int
  | [] => 0
  | a::s => a.w * shift a.x y + balance y s

theorem slopeBound (s : List Atom) (y t : Int) (hy : 0 < y) (ht : 0 ≤ t) :
    (2+t*y)*balance y s ≤ score y t s := by
  induction s with
  | nil => simp [score,balance]
  | cons a s ih =>
    have hx : 0 ≤ a.x := Int.le_of_lt a.hx
    have h := Int.mul_nonneg (Int.mul_nonneg ht hx) (Int.le_of_lt hy)
    have htgt := Int.mul_nonneg (square (a.x-y)) (show 0 ≤ 2*a.x+y+t*a.x*y by omega)
    rw [← tangent] at htgt
    have m := Int.mul_nonneg a.hw htgt
    rw [Int.mul_sub, Int.mul_left_comm a.w (2+t*y)] at m
    simp only [balance, score, Int.mul_add]
    omega

theorem noUnderestimate (s : List Atom) (y t : Int) (hy : 0 < y)
    (ht : 0 ≤ t) (mean : balance y s = 0) : 0 ≤ score y t s := by
  have h := slopeBound s y t hy ht
  rw [mean,Int.mul_zero] at h
  exact h

-- Yukawa exponential trial, lambda=s/2 and s=u/v
theorem trial (u v : Int) : u*u-u*v = u*(u-v) := by poly
theorem trialSign (u v : Int) (h : 0 < u) (k : u < v) : u*u-u*v < 0 := by
  have p := Int.mul_pos h (show 0 < v-u by omega)
  rw [Int.mul_sub] at p
  omega
-- Splitting F(k)/k² into Coulomb and Yukawa transforms with x=k² a²
theorem split (x : Int) : (x+4)*(x+4) - x*(x+4) - 4*x = 16 := by poly
theorem neutral (z r p i : Int) :
  2*(z*r*r-2*p+i*r*r*r) - 2*z*r*r = 2*i*r*r*r-4*p := by poly
theorem sensitivity (E d : Int) :
  (E+d)*(E+d) - E*E = d*(2*E+d) := by poly

#print axioms noUnderestimate
#print axioms trialSign
#print axioms split
#print axioms neutral
#print axioms sensitivity
end Thermal
