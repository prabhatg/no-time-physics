import Std
namespace Axis
-- Six times the lazy transition in one integer coordinate, using reflection at 0.
def step (f : Nat → Nat) : Nat → Nat
| 0 => 4*f 0 + 2*f 1
| j+1 => f j + 4*f (j+1) + f (j+2)
def counts : Nat → Nat → Nat
| 0 => fun j => if j=0 then 1 else 0
| n+1 => step (counts n)

theorem unimodal (n j : Nat) : counts n (j+1) ≤ counts n j := by
  induction n generalizing j with
  | zero => simp [counts]
  | succ n ih =>
    cases j with
    | zero =>
      have a := ih 0
      have b := ih 1
      change counts n 1 ≤ counts n 0 at a
      change counts n 2 ≤ counts n 1 at b
      simp only [counts,step]
      simp only [Nat.zero_add]
      omega
    | succ j =>
      have a := ih j
      have b := ih (j+1)
      have c := ih (j+2)
      change counts n (j+2) ≤ counts n (j+1) at b
      change counts n (j+1+2) ≤ counts n (j+2) at c
      simp only [counts,step]
      change counts n (j+1) + 4*counts n (j+2) + counts n (j+1+2) ≤ counts n j + 4*counts n (j+1)+counts n (j+2)
      omega

theorem support (n j : Nat) (h : n < j) : counts n j = 0 := by
  induction n generalizing j with
  | zero => simp [counts, Nat.ne_of_gt h]
  | succ n ih =>
    cases j with
    | zero => omega
    | succ j =>
      have a := ih j (by omega)
      have b := ih (j+1) (by omega)
      have c := ih (j+2) (by omega)
      simp [counts,step,a,b,c]

theorem edge (n : Nat) : counts n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have a := support n (n+1) (by omega)
    have b := support n (n+2) (by omega)
    simp [counts,step,a,b,ih]

theorem descending (n a b : Nat) (h : a ≤ b) : counts n b ≤ counts n a := by
  induction b with
  | zero =>
    have h0 : a=0 := by omega
    simp [h0]
  | succ b ih =>
    by_cases t : a=b+1
    · simp [t]
    · exact Nat.le_trans (unimodal n b) (ih (by omega))

def wind (n L : Nat) : Nat → Nat
| 0 => counts n 0
| j+1 => wind n L j + 2*counts n ((j+1)*L)
theorem order (n a b cap : Nat) (h : a ≤ b) : wind n b cap ≤ wind n a cap := by
  induction cap with
  | zero => exact Nat.le_refl _
  | succ j ih =>
    have h1 := descending n _ _ (Nat.mul_le_mul_left (j+1) h)
    simp only [wind]
    omega

theorem strict (a b cap : Nat) (h : a < b) :
    wind a b (cap+1) < wind a a (cap+1) := by
  induction cap with
  | zero =>
    simp [wind, edge, support a b h]
  | succ j ih =>
    have h1 := descending a _ _ (Nat.mul_le_mul_left (j+2) (Nat.le_of_lt h))
    change wind a b (j+1)+2*counts a ((j+1+1)*b) < wind a a (j+1)+2*counts a ((j+1+1)*a)
    change counts a ((j+1+1)*b) ≤ counts a ((j+1+1)*a) at h1
    omega

-- F is a lifted vacuum response. Read the zero Matsubara slice in a rotated direction.
theorem lift {X : Type} (zero : X) (F G : X → X → X → X → Int)
    (f : ∀ w p q, F w p q zero = F zero p q w)
    (g : ∀ w p q, G w p q zero = G zero p q w)
    (read : ∀ p q r, F zero p q r = G zero p q r)
    (w p q : X) : F w p q zero = G w p q zero := by
  rw [f,g,read]

theorem windingPrice (x y z : Int) :
 (x+y+z)*(x+y+z) = x*x + y*y + z*z + 2*(x*y+x*z+y*z) := by
  rw [show (2:Int)*(x*y+x*z+y*z) = (x*y+x*z+y*z)+(x*y+x*z+y*z) by omega]
  simp only [Int.add_mul,Int.mul_add,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega
#print axioms strict
end Axis
