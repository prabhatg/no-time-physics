import Std
namespace Hops

-- A full link integral on an open walk telescopes to the endpoint gauge change.
def grad (u : Nat → Int) (p : Nat) : List Nat → Int
| [] => 0
| q :: tail => (u q-u p) + grad u q tail
def endpoint (p : Nat) : List Nat → Nat
| [] => p
| q :: tail => endpoint q tail

theorem ward (u : Nat → Int) (p : Nat) (l : List Nat) :
    grad u p l = u (endpoint p l) - u p := by
  induction l generalizing p with
  | nil => simp [grad,endpoint]
  | cons q t ih =>
    simp only [grad,endpoint,ih]
    omega

-- Each choice changes the distinguished link by one, so one outcome pays.
theorem switch (j : Int) (r s cost unit : Nat) (_c : cost ≤ unit)
    (r₀ : r ≤ unit) (s₀ : s ≤ unit)
    (hr : j ≠ 0 → r ≤ cost) (hs : j+1 ≠ 0 → s ≤ cost) :
    r+s ≤ unit+cost := by
  by_cases h : j = 0
  · have := hs (by omega)
    omega
  · have := hr h
    omega

-- Candidate blocks selected at levels spaced four apart have disjoint links.
theorem disjoint (x y n m a b : Int) (i : n < m)
   (j : 4*n ≤ x) (k : x ≤ 4*n+1)
   (l : 4*m ≤ y) (r : y ≤ 4*m+1)
   (h : a ≤ x+1) (g : y-1 ≤ b) : a < b := by omega

-- An integer prefix for the conditional expectation bound after one crossing.
-- 64 ordered pairs = 16 nonturns + 24 alternative pairs of orthogonal routes.
theorem one (unit cost : Nat) :
    16*unit+24*(unit+cost)=40*unit+24*cost := by omega

theorem iterate (f : Nat → Nat) (n d : Nat)
    (next : ∀ j, f (j+1)*d ≤ f j*n) (k : Nat) :
    f k*d^k ≤ f 0*n^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h := Nat.mul_le_mul_right (d^k) (next k)
    have l := Nat.mul_le_mul_right n ih
    rw [Nat.mul_right_comm (f k) n (d^k)] at h
    rw [Nat.pow_succ, Nat.pow_succ, ←Nat.mul_assoc, ←Nat.mul_assoc, Nat.mul_right_comm (f (k+1)) (d^k) d]
    exact Nat.le_trans h l

theorem shell (r : Int) :
    (r+1)^4 - (r-1)^4 = 8*(r*r*r) + 8*r := by
  rw [show (8:Int)=1+1+1+1+1+1+1+1 by decide]
  simp only [show 4=Nat.succ (Nat.succ (Nat.succ (Nat.succ 0))) by rfl, Int.pow_succ,
    Int.pow_zero, Int.one_mul, Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_sub,
    Int.mul_one, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega
#print axioms ward
#print axioms switch
#print axioms disjoint
#print axioms one
#print axioms iterate
#print axioms shell
end Hops
