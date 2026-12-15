import Std
namespace Pair
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem factor (y b q : Int) :
  (y+b)*((y+b)+q) - y*(y+q) = b*(2*y+q+b) := by poly
theorem density (x y u v : Int) :
  (x+y)*(x+y)-4*(u*u+v*v)=(x-y)*(x-y)+4*(x*y-u*u-v*v) := by poly
theorem sq (x : Int) : 0 ≤ x*x := by
  rcases Int.le_total 0 x with h|h
  · exact Int.mul_nonneg h h
  · have w := Int.mul_nonneg (show 0 ≤ -x by omega) (show 0 ≤ -x by omega)
    rw [Int.neg_mul_neg] at w
    exact w
theorem double (x y : Int) : 2*x*y ≤ x*x+y*y := by
  have h := sq (x-y)
  have e : (x-y)*(x-y)=x*x+y*y-2*x*y := by poly
  omega
def safe : List (Nat × Nat) → Prop
 | [] => True
 | p::ps => p.1 ≤ p.2 ∧ safe ps
def tr : List (Nat × Nat) → Nat
 | [] => 0
 | p::ps => p.1 + tr ps
def cost : List (Nat × Nat) → Nat
 | [] => 0
 | p::ps => p.2 + cost ps
theorem allOrders (ps : List (Nat × Nat)) (h : safe ps) : tr ps ≤ cost ps := by
  induction ps with
  | nil => exact Nat.le_refl 0
  | cons p ps ih =>
    simp only [safe] at h
    exact Nat.add_le_add h.1 (ih h.2)
theorem gap (q s t : Nat) (p : List (Nat × Nat)) (h : safe p)
   (hs : t+q ≤ s) : t+tr p + q ≤ s+cost p := by
   have := allOrders p h
   omega
theorem momentStep (x a b p q : Nat) (h : a*x ≤ b) (r : p ≤ q) :
    p*(a*x) ≤ q*b := Nat.mul_le_mul r h
theorem required (A C T B R : Nat) (c : T ≤ C) (h : A*C*C ≤ B*R) :
    A*T*T ≤ B*R := by
  exact Nat.le_trans (Nat.mul_le_mul (Nat.mul_le_mul_left A c) c) h
theorem onePole (s x y w : Nat) (e : x < y) (l : y < s) (p : 0 < w) :
   w*(s-y) < w*(s-x) := by
   exact Nat.mul_lt_mul_of_pos_left (by omega) p
theorem binding (a b x : Int) (p : 0 < x) (q : x < a-b) :
  b < b+x ∧ b+x < a := by omega
theorem twoScales (a b c : Int) : 24*(a-b)-(c-24*b) = 24*a-c := by omega
theorem dispersion (x m k p : Int) (h : x*x-m*m = k*p*p) :
 (2*x)*(2*x)-(2*m)*(2*m) = k*(2*p)*(2*p) := by
 have a : (2*x)*(2*x)-(2*m)*(2*m)=4*(x*x-m*m) := by poly
 rw [a,h]
 poly
#print axioms allOrders
#print axioms required
#print axioms dispersion
end Pair

namespace Budget
def count : List Int → Int
| [] => 0
| _ :: l => 1 + count l
def total : List Int → Int
| [] => 0
| x :: l => x + total l
def second : List Int → Int
| [] => 0
| x :: l => x*x + second l
def centered (a b : Int) : List Int → Int
| [] => 0
| x :: l => (a*x-b)*(a*x-b) + centered a b l

theorem positive (a b : Int) (l : List Int) : 0 ≤ centered a b l := by
  induction l with
  | nil => exact Int.le_refl 0
  | cons x l ih => exact Int.add_nonneg (Pair.sq _) ih
theorem expansion (a b : Int) (l : List Int) :
    centered a b l = a*a*second l - 2*a*b*total l + b*b*count l := by
  induction l with
  | nil => simp [centered, second, total, count]
  | cons x l ih =>
    simp only [centered, second, total, count, ih]
    poly
theorem variance (l : List Int) :
    0 ≤ count l*(count l*second l-total l*total l) := by
  have h := positive (count l) (total l) l
  rw [expansion] at h
  have e : count l*count l*second l-2*count l*total l*total l+total l*total l*count l =
    count l*(count l*second l-total l*total l) := by poly
  rw [e] at h
  exact h
#print axioms variance
end Budget
