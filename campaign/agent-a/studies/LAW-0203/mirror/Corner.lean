import Std
namespace Corner

-- In the interaction eigenbasis only parity-changing matrix elements enter.
theorem odd_inverse (m n : Int)
    (h : (m=1 ∧ (n=0 ∨ n=2)) ∨ (n=1 ∧ (m=0 ∨ m=2))) :
    (m-n)*(m-n) = 1 := by
  have d : m-n=1 ∨ m-n = -1 := by omega
  rcases d with h1|h1 <;> rw [h1] <;> decide

-- A right null vector for the truncated normal difference, all lengths.
theorem geometric (b : Int) (j : Nat) :
    b * b^j - b^(j+1) = 0 := by
  rw [Int.pow_succ, Int.mul_comm]
  omega

-- In any additive group of operators, after absorbing coefficients.
class Sums (V : Type) extends Add V, Neg V, OfNat V 0 where
  assoc : ∀ a b c : V, a + (b + c) = (a + b) + c
  neg_left : ∀ a : V, -a + a = 0
  zero_left : ∀ a : V, 0 + a = a
open Sums
theorem dressing {V : Type} [Sums V] (D : V → V)
    (add : ∀ a b, D (a + b) = D a + D b)
    (c a d f : V) (h : D c = -d) (k : D a = d + f) :
    D (c + a) = f := by
  rw [add, h, k, assoc, neg_left, zero_left]

-- Cleared linear bounds on spectral weights in any common integer ticks.
theorem strong (out rest repair err scale : Int)
    (s : scale > 0)
    (h : out ≤ 2*repair + 2*rest)
    (j : 4*repair ≤ 169*2*scale)
    (k : rest ≤ 10000*err)
    (m : 4*err ≤ 169*2*25*610*610*scale) :
    100*out < 67108864*67108864*scale := by omega

theorem weak (inside x y scale : Int) (s : scale>0)
    (h : inside ≤ 2*x + 2*y)
    (j : 9*10000*x ≤ 4*scale)
    (k : 9*256*y ≤ 8*scale) :
    100*inside < scale := by omega

#print axioms odd_inverse
#print axioms geometric
#print axioms dressing
#print axioms strong
#print axioms weak
end Corner
