import Std
namespace Pair
-- A positive quadratic loss beats any affine term, using common energy ticks.
theorem below (c d k b n : Nat) (pos : 1 ≤ c)
    (size : d + k + b + 1 ≤ n) :
    d*n + k + b < c*n*n := by
  have a := Nat.mul_le_mul_right n size
  have hn : 1 ≤ n := by omega
  have hk := Nat.mul_le_mul_left k hn
  have hb := Nat.mul_le_mul_left b hn
  have hc := Nat.mul_le_mul_right n (Nat.mul_le_mul_right n pos)
  simp only [Nat.add_mul,Nat.one_mul,Nat.mul_one] at a hk hb hc
  omega

theorem displacement (x j : Int) :
    x*x + 2*j*x + j*j = (x+j)*(x+j) := by
  simp only [Int.add_mul,Int.mul_add]
  rw [Int.mul_comm x j, Int.mul_assoc]
  omega

theorem pencilInterval (lower root upper : Int) (_h : lower ≤ root)
    (k : root ≤ upper) (target : Int) (miss : upper < target) :
    root < target := by omega
#print axioms below
#print axioms displacement
#print axioms pencilInterval
end Pair
