import Std
namespace Flux

-- Clear common denominators of the weights and the two real coordinates.
-- This is the per-entry polarization identity, applied also to imaginary parts.
def weighted {I : Type} (w u : I → Int) : List I → Int
  | [] => 0
  | i::t => w i * u i + weighted w u t

theorem expand {I : Type} (w x y : I → Int) (a b : Int) (s : List I) :
    weighted w (fun i => (x i-a)*(y i-b)) s =
    weighted w (fun i => x i*y i) s - weighted w x s*b -
      weighted w y s*a + weighted w (fun _ => 1) s*a*b := by
  induction s with
  | nil => simp [weighted]
  | cons i t ih =>
    rw [weighted, ih]
    simp only [weighted, Int.mul_sub, Int.sub_mul, Int.add_mul, Int.mul_one,
      ← Int.mul_assoc]
    rw [Int.mul_right_comm (w i) a (y i)]
    omega

theorem flux {I : Type} (w x y : I → Int) (a b : Int) (s : List I)
    (mx : weighted w x s = weighted w (fun _ => 1) s*a)
    (my : weighted w y s = weighted w (fun _ => 1) s*b) :
    weighted w (fun i => (x i-a)*(y i-b)) s +
      weighted w (fun _ => 1) s*a*b = weighted w (fun i => x i*y i) s := by
  rw [expand, mx, my, Int.mul_right_comm _ b a]
  omega

-- Coefficient of an arbitrary vertex potential on a path.
def incidence (f : Nat → Int) (i j : Nat) : List Nat → Int
  | [] => f j-f i
  | u::t => f u-f i + incidence f u j t

theorem telescope (f : Nat → Int) (i j : Nat) (s : List Nat) :
    incidence f i j s = f j - f i := by
  induction s generalizing i with
  | nil => rfl
  | cons u t ih =>
    rw [incidence, ih]
    omega

theorem interior (f : Nat → Int) (i j : Nat) (s : List Nat)
    (lo : f i=0) (hi : f j=0) : incidence f i j s = 0 := by
  rw [telescope,lo,hi]
  decide

theorem cut (f : Nat → Int) (i j : Nat) (s : List Nat)
    (lo : f i=0) (hi : f j=1) : incidence f i j s = 1 := by
  rw [telescope,lo,hi]
  decide

#print axioms flux
#print axioms interior
#print axioms cut
end Flux
