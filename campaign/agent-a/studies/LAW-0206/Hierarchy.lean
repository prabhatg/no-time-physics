import Std
namespace Hierarchy
-- Signed heat coefficients at xi = 1/4. Newton is doubled.
def c (S D : Int) := S-2*D
def h (S D : Int) := -S+2*D
theorem vanish (n : Int) : c (2*n) n = 0 ∧ h (2*n) n = 0 := by
  unfold c h
  omega

def term (a x : Int) := a*x
theorem four_and_newton (n a b z l u v w : Int) :
    let C := c (2*n) n
    let H := h (2*n) n
    term C a = 0 ∧ term C b = 0 ∧ term C z = 0 ∧ term C l = 0 ∧
      term H u = 0 ∧ term H v = 0 ∧ term H w = 0 := by
  simp [term, (vanish n).1, (vanish n).2]

-- Weights are left abstract (for example logarithms of masses times powers).
theorem arbitraryWeight {α : Type} (f : Int → α) (z : α) (hz : f 0 = z) (n : Int) :
    f (c (2*n) n) = z ∧ f (h (2*n) n) = z := by
  rw [(vanish n).1,(vanish n).2]
  exact ⟨hz,hz⟩
theorem family : (9+3*4+3*1 : Int) = 24 ∧ (4*24 : Int) = 32*3 := by decide
theorem magnetic (a : Int) (ha : 0<a) : 75*9+a > 75*9 := by omega
theorem strict (n a loss : Int) (hn : 0<n) (ha : a<1) (hl : 0<loss) :
    n*a-loss<n := by
  have ht := Int.mul_lt_mul_of_pos_left ha hn
  omega
#print axioms vanish
#print axioms four_and_newton
#print axioms arbitraryWeight
#print axioms family
#print axioms magnetic
#print axioms strict
end Hierarchy
