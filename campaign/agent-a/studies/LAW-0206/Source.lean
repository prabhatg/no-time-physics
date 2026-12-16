import Std
namespace Source
-- Rational identities can be cleared row by row. x,y are propagator readings,
-- a and h the derivative and mass terms in the response to stress.
def row (q r : Int) (v : Int × Int × Int × Int) : Prop :=
  q*v.2.2.1 + v.2.2.2 = v.2.1 ∧ r*v.2.2.1 + v.2.2.2 = v.1

theorem mode (q r t a : Int) :
    row q r ((r+t)*a,(q+t)*a,a,t*a) := by
  simp [row,Int.add_mul]

theorem sumRule (q r : Int) (l : List (Int × Int × Int × Int))
    (h : ∀ v ∈ l, row q r v) :
    (r-q)*(l.map (fun v => v.2.2.1)).sum =
    (l.map Prod.fst).sum - (l.map (fun v => v.2.1)).sum := by
  induction l with
  | nil => simp
  | cons v l ih =>
    have hv := h v (by simp)
    unfold row at hv
    have hh := ih (fun w hw => h w (List.mem_cons_of_mem _ hw))
    simp only [List.map_cons,List.sum_cons,Int.mul_add]
    rw [hh, Int.sub_mul]
    omega

theorem ambiguity (q a b : Int) (nq : q ≠ 0) (ne : a ≠ b) :
    q*a ≠ q*b := by
  intro he
  have hh : q*(a-b)=0 := by rw [Int.mul_sub, he, Int.sub_self]
  rcases Int.mul_eq_zero.mp hh with h|h
  · contradiction
  · omega

-- Finite weighted integral bound, scaled to common denominators.
def mass (r : List (Nat × Nat)) := (r.map Prod.fst).sum
def integral (r : List (Nat × Nat)) := (r.map (fun v => v.1*v.2)).sum
theorem tail (r : List (Nat × Nat)) (bound : Nat)
    (hb : ∀ x ∈ r, x.2 ≤ bound) :
    integral r ≤ mass r * bound := by
  induction r with
  | nil => simp [integral]
  | cons x l ih =>
    have h := Nat.mul_le_mul_left x.1 (hb x (by simp))
    have k := ih (fun w hw => hb w (List.mem_cons_of_mem _ hw))
    simp [integral,mass,Nat.add_mul] at k ⊢
    exact Nat.add_le_add h k

-- Cancellation of source and field stress, including support.
theorem support (source field brace : Int) (h : source+field+brace=0) :
    source+field = -brace := by omega

theorem pump (gap n k pin rest : Nat) (h : pin=n*gap)
    (h1 : k ≤ n) (h2 : rest=(n-k)*gap) :
    k*gap+rest=pin := by rw [h2, ←Nat.add_mul,Nat.add_sub_of_le h1,h]

theorem vacuum (gap k : Nat) (hg : 0 < gap) (h : k*gap ≤ 0) :
    k=0 := by
  apply Classical.byContradiction
  intro hn
  have hp := Nat.mul_pos (Nat.pos_of_ne_zero hn) hg
  omega

-- Two gaps with common visibility, including an unknown efficiency.
theorem ratio (a b gain : Int) : (gain*a)*b = (gain*b)*a := by
  rw [Int.mul_assoc,Int.mul_assoc,Int.mul_comm a b]
theorem scaled (k L n : Nat) : (n*k)*L=k*(n*L) := by
  rw [Nat.mul_comm n k,Nat.mul_assoc]

#print axioms mode
#print axioms sumRule
#print axioms ambiguity
#print axioms tail
#print axioms support
#print axioms pump
#print axioms vacuum
#print axioms ratio
#print axioms scaled
end Source
