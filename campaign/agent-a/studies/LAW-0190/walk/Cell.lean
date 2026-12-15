import Std
namespace Cell
set_option maxHeartbeats 5000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Cleared scalar reductions. Tail sums count the first moment on a nonnegative
-- integer grid. A causal strict shift by one moves each tail to the next.
inductive Dom : List Nat → List Nat → Prop where
  | nil : Dom [] []
  | cons {x y : Nat} {xs ys : List Nat} (a : x≤y) (b : Dom xs ys) : Dom (x::xs) (y::ys)
theorem tails (ys xs : List Nat) (h : Dom xs ys) :
    xs.sum ≤ ys.sum := by
  induction h with
  | nil => simp
  | cons a _ ih => simp only [List.sum_cons];omega

theorem strict (ys xs : List Nat) (h : Dom xs ys)
    (m : Nat) (p : m>0) : xs.sum < (m::ys).sum := by
  have t := tails ys xs h
  simp only [List.sum_cons]
  omega

-- Input and output histograms are nonnegative counts indexed from u = 0.
def tailTable : List Nat → List Nat
| [] => []
| _ :: rest => rest.sum :: tailTable rest

def moment : List Nat → Nat
| [] => 0
| _ :: rest => rest.sum + moment rest

theorem count (l : List Nat) : moment l = (tailTable l).sum := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [moment, tailTable, List.sum_cons, ih]

theorem shiftCosts (ins outs : List Nat) (t : List Nat) (m : Nat)
    (h₁ : tailTable outs = m::t) (h₂ : Dom (tailTable ins) t)
    (p : 0 < m) : moment ins < moment outs := by
  rw [count, count, h₁]
  exact strict t _ h₂ m p

theorem affine (a b r : Int) (h : a < b) (zero : a=r) (eq : b=r) :
  False := by omega

theorem deficit (a b : Int) :
    (a+b)*(a+b)+(a-b)*(a-b)=2*a*a+2*b*b := by poly

theorem spin (a b : Int) :
    2*a*a ≤ (a+b)*(a+b)+(a-b)*(a-b) := by
  rw [deficit]
  have h : 0 ≤ b*b := by
    by_cases e : 0 ≤ b
    · exact Int.mul_nonneg e e
    · have f : (-b)*(-b) = b*b := by poly
      rw [← f]
      exact Int.mul_nonneg (by omega) (by omega)
  rw [Int.mul_assoc 2 b b]
  omega

theorem volume (alpha v w g : Int) :
    (1-alpha)*(v-alpha*(w+g*g))-(alpha*g)*(alpha*g)
     = (1-alpha)*(v-alpha*w)-alpha*g*g := by poly

theorem cleared (a b v w g : Int) :
    (b-a)*(b*v-a*(w+g*g))-(a*g)*(a*g)
    = (b-a)*(b*v-a*w)-a*b*g*g := by poly

theorem oneSource (a b c : Int) (h : a < b) (unit : c=1) : c*a ≠ b := by
  rw [unit, Int.one_mul];omega

theorem ports (s e r a b : Nat) (supply : s+a=e) (output : r+b=e) :
    s+a=r+b := by omega

theorem shift (m : Nat) (h : 2 ≤ m) : (m-2)*2+4=2*m := by omega

#print axioms strict
#print axioms spin
#print axioms volume
end Cell
