import Std
namespace Flow

-- Z-valued coefficients, interpreted after a common denominator.
theorem current (u v w z a b : Int) :
    (u*(a*z+b*w)-v*(a*w-b*z)) +
    (w*(a*v-b*u)-z*(a*u+b*v)) = 0 := by
  simp only [Int.mul_add,Int.mul_sub]
  rw [Int.mul_left_comm u a z, Int.mul_left_comm v a w,
      Int.mul_left_comm u b w, Int.mul_left_comm v b z,
      Int.mul_left_comm w a v, Int.mul_left_comm z a u,
      Int.mul_left_comm w b u, Int.mul_left_comm z b v,
      Int.mul_comm u z, Int.mul_comm u w, Int.mul_comm v w,
      Int.mul_comm v z]
  omega

def total {I : Type} (f : I → Int) : List I → Int
  | [] => 0
  | i::is => f i + total f is

theorem swap {I : Type} (s r : List I) (f : I → I → Int) :
    total (fun i => total (f i) r) s =
    total (fun j => total (fun i => f i j) s) r := by
  induction s with
  | nil =>
    induction r with
    | nil => rfl
    | cons a r ih =>
      simp only [total] at ih ⊢
      omega
  | cons a s ih =>
    rw [total,ih]
    clear ih
    induction r with
    | nil => simp [total]
    | cons b r ih =>
      simp only [total] at ih ⊢
      omega

-- A i j = integrated current J_ij up to site i's own time.
-- J_ji is its negative. Twice the raw discrepancy is the total shear.
theorem correction {I : Type} (A : I → I → Int) (s : List I) :
    total (fun i => total (fun j => A i j - (- A j i)) s) s =
    2 * total (fun i => total (A i) s) s := by
  have add (f g : I → Int) :
      total (fun i => f i - -g i) s = total f s + total g s := by
    induction s with
    | nil => simp [total]
    | cons i s ih => rw [total, ih, total, total]; omega
  simp only [add]
  clear add
  have h (f g : I → Int) :
      total (fun i => f i + g i) s = total f s + total g s := by
    induction s with
    | nil => simp [total]
    | cons i s ih => rw [total, ih, total, total]; omega
  rw [h, ← swap s s A]
  omega
#print axioms current
#print axioms correction
end Flow
