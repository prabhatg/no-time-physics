import Std
namespace Hops
set_option maxHeartbeats 7000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem path (a b c s t u : Int) : (a+t-s)+(b+u-t)+(c+s-u)=a+b+c := by omega

theorem loop (a b c d x y z t : Int) :
 (a+y-x)+(b+t-y)-(c+z-x)-(d+t-z)=a+b-c-d := by omega

-- Distributional boundary and interior leading coefficient with b = f² / 4.
theorem tail (m b w : Int) :
  4*((-3*m-b*w)+2*w*(-b))+12*(m+b*w)=0 := by poly

theorem two_link (n : Int) : 0 ≤ (n-9)*(n-10) := by
 by_cases h : n ≤ 9
 · have e : (n-9)*(n-10)=(9-n)*(10-n) := by poly
   rw [e]; exact Int.mul_nonneg (by omega) (by omega)
 · exact Int.mul_nonneg (by omega) (by omega)

theorem integerFloor (n c : Int) :
 (n-c)*(n-c)-(19-2*c)*(n-c)-(c-9)*(10-c)=(n-9)*(n-10) := by poly

theorem fivePercent : 400*42*57 > 943*943 := by decide

-- The k interior Bernoulli factors cancel in the path weight.
theorem cancel (p r : Nat) (k : Nat) : (p*r)^k=p^k*r^k := by
 induction k with
 | zero => simp
 | succ k ih =>
   rw [Nat.pow_succ,ih,Nat.pow_succ,Nat.pow_succ]
   simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]

-- p = a/b and positive-degree contributions have factors <= p.
theorem attenuate (a b : Nat) (h : a ≤ b) (k : Nat) :
 a^(k+1) ≤ a*b^k := by
 rw [Nat.pow_succ, Nat.mul_comm]
 exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h k)

theorem sum_bound (f g : Nat → Nat) (h : ∀ i, f i ≤ g i) (s : List Nat) :
 (s.map f).sum ≤ (s.map g).sum := by
 induction s with
 | nil => simp
 | cons a t ih =>
   simp only [List.map_cons,List.sum_cons]
   exact Nat.add_le_add (h a) ih

theorem null_pair (x y : Int) : 8*(x*(1-y))*(x*(1-y)) - x*x - y*y =
    8*x*x*y*y-16*x*x*y+7*x*x-y*y := by poly

theorem scalar_floor (m q s : Int) :
 (m+q)*(m+q)-m*m+s=2*m*q+q*q+s := by poly

#print axioms integerFloor
#print axioms attenuate
#print axioms cancel
end Hops
