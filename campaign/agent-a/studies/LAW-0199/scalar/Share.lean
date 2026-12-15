import Std
namespace Share

-- Link wrapping cannot alter the total signed current across one hop.
theorem seam (i j h r : Int) (wrap : i+h=j+8*r) :
    j-i+8*r=h := by omega

-- A particle and a hole above the half-filled reference carry net zero.
theorem sea (occEven occOdd : Int) :
    occEven-(4-occOdd)=occEven+occOdd-4 := by omega

-- Periodic threshold of two tagged charges at total index two.
def cost (a b c d e : Int) (i : Nat) : Int :=
  if i=0 then a else if i=1 ∨ i=7 then b else if i=2 ∨ i=6 then c
  else if i=3 ∨ i=5 then d else e

theorem balanced (a b c d e : Int) (i : Nat) (h : i<8)
   (u : a≤b) (v : 2*b≤a+c) (w : b≤d) (x : b≤e) :
   2*b ≤ cost a b c d e i + cost a b c d e ((10-i)%8) := by
  unfold cost
  repeat' split
  all_goals omega

theorem extra (a b n : Nat) (floor : 99 ≤ a) (lim : 284 ≥ b)
    (charges : 3 ≤ n) : b < n*a := by
  have h := Nat.mul_le_mul charges floor
  omega

-- Shifted Gram inequality with a common amplitude unit.
theorem gram (N H error gram : Int)
   (hn : 0<N) (pos : 0 ≤ gram) (er : error < 9*N)
   (eq : H + 10*N = gram-error) : 0 < H+20*N := by omega

-- Null for a factorized momentum block.
theorem tensor (E₁ E₂ V₁ V₂ : Int) :
   (E₁-V₁)+(E₂-V₂)-((E₁+E₂)-(V₁+V₂))=0 := by omega
#print axioms seam
#print axioms sea
#print axioms balanced
#print axioms extra
#print axioms gram
#print axioms tensor
end Share
