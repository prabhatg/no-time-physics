import Std
namespace Edge

-- Cleared squared return bound, from 2n p_n² ≤ 1 and the ratio cap.
theorem returnStep (n p q a b : Nat)
 (prev : 2*n*p ≤ q) (ratio : (n+1)*a ≤ n*b) :
  2*(n+1)*(p*a) ≤ q*b := by
  have x := Nat.mul_le_mul_left (2*p) ratio
  have y := Nat.mul_le_mul_right b prev
  have z : 2*p*(n*b)=2*n*p*b := by ac_rfl
  have t : 2*(n+1)*(p*a)=2*p*((n+1)*a) := by ac_rfl
  rw [t]
  rw [z] at x
  exact Nat.le_trans x y

-- A list can encode either the spectator sum or pairs of string endpoints.
def weight : List (Nat × Nat) → Nat
| [] => 0
| (w,_)::xs => w + weight xs
def power : List (Nat × Nat) → Nat
| [] => 0
| (w,v)::xs => w*v + power xs
theorem strings (xs : List (Nat × Nat)) (k : Nat)
 (h : ∀ x ∈ xs, x.2 ≤ k) : power xs ≤ weight xs*k := by
 induction xs with
 | nil => simp [weight,power]
 | cons a xs ih =>
   obtain ⟨w,v⟩ := a
   have f := Nat.mul_le_mul_left w (h (w,v) (by simp))
   have g := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
   simp only [weight,power,Nat.add_mul]
   exact Nat.add_le_add f g

theorem halfTime (t s r : Nat) (h : t ≤ s+r) :
 (t+1)/2 ≤ s ∨ (t+1)/2 ≤ r := by omega

theorem reject (cap goal charged other : Nat) (bound : charged+other ≤ cap)
 (strong : goal ≤ charged) (test : cap < goal) : False := by omega

-- The local sequence is blind for all lags, despite a positive distant mode.
def record (a b z t : Nat) := a^t + z*b^t
theorem blind (a b c t : Nat) : record a b 0 t = record a c 0 t := by
 simp [record]
theorem detectable (a b c : Nat) (gap : c < b) :
 record a c 1 1 < record a b 1 1 := by simp [record,gap]
theorem diluted (k : Nat) (hk : k>1) : k < k*k := by
 simpa using Nat.mul_lt_mul_of_pos_left hk (show 0<k by omega)

#print axioms returnStep
#print axioms strings
#print axioms blind
end Edge
