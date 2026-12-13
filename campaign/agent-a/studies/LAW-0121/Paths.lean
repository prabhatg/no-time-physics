import Std
namespace Paths

inductive Move where
  | up | down | hold
  deriving DecidableEq

def up : List Move → Nat
  | [] => 0
  | .up::xs => up xs+1
  | _::xs => up xs

def down : List Move → Nat
  | [] => 0
  | .down::xs => down xs+1
  | _::xs => down xs

def change : Move → Int
  | .up => 1
  | .down => -1
  | .hold => 0

def net (xs : List Move) : Int := (xs.map change).sum

theorem displacement (xs : List Move) : net xs = (up xs:Int) - down xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    unfold net at *
    cases a <;> simp only [List.map_cons,List.sum_cons,up,down,change,Int.natCast_add] <;> omega

theorem spent (xs : List Move) (q : Int) :
    (xs.map (fun a => q*change a)).sum = q*net xs := by
  induction xs with
  | nil => simp [net]
  | cons a xs ih =>
    unfold net at *
    simp only [List.map_cons,List.sum_cons,ih,Int.mul_add]

theorem heat (xs : List Move) (w L : Int) (h : net xs=L) :
    (xs.map (fun a => w*change a)).sum = w*L := by rw [spent,h]

theorem crossing (xs : List Move) (L : Nat) (h : net xs=L) :
    up xs + down xs = L + 2*down xs := by
  rw [displacement] at h
  omega

-- Each hop contributes at most a/b and each hold at most one. Use
-- nonnegative numerators for moduli and clear denominators.
def product (a s : Nat) : List Move → Nat
  | [] => 1
  | .hold::xs => s*product a s xs
  | _::xs => a*product a s xs

theorem productBound (a s b : Nat) (hs : s≤b) (xs : List Move) :
    product a s xs * b^(up xs+down xs) ≤ a^(up xs+down xs) * b^xs.length := by
  induction xs with
  | nil => simp [product,up,down]
  | cons x xs ih =>
    cases x with
    | hold =>
      simp only [product,up,down,List.length_cons,Nat.pow_succ]
      have k := Nat.mul_le_mul hs ih
      simpa only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using k
    | up | down =>
      simp only [product,up,down,List.length_cons,Nat.add_right_comm (up xs) 1,
        ← Nat.add_assoc (up xs) (down xs) 1]
      have k := Nat.mul_le_mul_left (a*b) ih
      simp only [Nat.pow_succ]
      simpa only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using k

theorem visibility (a s b L : Nat) (hs : s≤b) (ha : a≤b) (hb : 0<b)
    (xs : List Move) (h : net xs = L) :
    product a s xs * b^L ≤ a^L * b^xs.length := by
  have k := productBound a s b hs xs
  rw [crossing xs L h,Nat.pow_add,Nat.pow_add] at k
  have p : a^(2*down xs) ≤ b^(2*down xs) := Nat.pow_le_pow_left ha _
  have l := Nat.mul_le_mul_right (b^xs.length) (Nat.mul_le_mul_left (a^L) p)
  have t := Nat.le_trans k l
  rw [←Nat.mul_assoc, Nat.mul_right_comm (a^L)] at t
  exact Nat.le_of_mul_le_mul_right t (Nat.pow_pos hb)

-- If every weighted path respects a bound, pooling over any selected
-- subset with nonnegative path weights respects it too.
theorem pool (X Y : Nat) (rows : List (Nat × Nat))
    (h : ∀ r ∈ rows, r.1*Y ≤ X*r.2) :
    (rows.map Prod.fst).sum*Y ≤ X*(rows.map Prod.snd).sum := by
  induction rows with
  | nil => simp
  | cons r rows ih =>
    have u := h r (by simp)
    have v := ih (by intro s hs; exact h s (by simp [hs]))
    simp only [List.map_cons,List.sum_cons,Nat.add_mul,Nat.mul_add]
    exact Nat.add_le_add u v

-- Arbitrary padding events cannot alter the status of an event-only reader.
variable {S : Type}
def run (f : S → Move → S) (s : S) (xs : List (Option Move)) :=
  xs.foldl (fun acc a => match a with | some x => f acc x | none => acc) s

theorem silence (f : S → Move → S) (s : S) (xs : List (Option Move)) :
    run f s xs = (xs.filterMap id).foldl f s := by
  induction xs generalizing s with
  | nil => rfl
  | cons m xs ih =>
    cases m with
    | none => exact ih s
    | some x => exact ih (f s x)

theorem sameLedger (f : S → Move → S) (s : S) (xs ys : List (Option Move))
    (h : xs.filterMap id=ys.filterMap id) : run f s xs=run f s ys := by
  rw [silence,silence,h]

#print axioms displacement
#print axioms spent
#print axioms heat
#print axioms crossing
#print axioms productBound
#print axioms visibility
#print axioms pool
#print axioms silence
#print axioms sameLedger
end Paths
