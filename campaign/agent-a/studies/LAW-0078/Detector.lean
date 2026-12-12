import Lean

namespace Law0078

-- Energy labels may be exact real numbers or an arbitrary encoding.
-- Repetitions in the apparatus list allow degenerate levels.
theorem channel_count {α : Type} [DecidableEq α] (lines bank : List α)
    (uniq : lines.Nodup) (coverage : ∀ x ∈ lines, x ∈ bank) :
    lines.length ≤ bank.length := by
  induction lines generalizing bank with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp uniq
    have found : x ∈ bank := coverage x (by simp)
    have step : ∀ y ∈ xs, y ∈ bank.erase x := by
      intro y hy
      have different : y ≠ x := by
        intro h
        subst y
        exact fresh hy
      exact (List.mem_erase_of_ne different).mpr (coverage y (by simp [hy]))
    have short := ih (bank.erase x) tail step
    rw [List.length_erase_of_mem found] at short
    have pos : 0 < bank.length := List.length_pos_of_mem found
    simp only [List.length_cons]
    omega

-- If U commutes with a diagonal Hamiltonian, nonzero matrix entries
-- can only connect equal labels. Assume cancellation on a nonzero entry.
theorem closed_absorber {α β : Type} [DecidableEq α]
    (lines bank : List α) (uniq : lines.Nodup)
    (amp : α → α → β) (zero : β) (scale : α → β → β)
    (cancel : ∀ a b v, v ≠ zero → scale a v = scale b v → a = b)
    (commute : ∀ a ∈ lines, ∀ b ∈ bank, scale a (amp a b) = scale b (amp a b))
    (success : ∀ a ∈ lines, ∃ b ∈ bank, amp a b ≠ zero) :
    lines.length ≤ bank.length := by
  apply channel_count lines bank uniq
  intro a ha
  obtain ⟨b,hb,hn⟩ := success a ha
  have same := cancel a b _ hn (commute a ha b hb)
  rw [same]
  exact hb

theorem four_arrays (n : Nat) (hn : n=23 ∨ n=37 ∨ n=50 ∨ n=65) :
    2 < n := by omega

-- A positive two-line transfer can take at most the largest two weights
-- (common denominator). All other lines are bounded by the runner-up.
theorem best_pair (a b x y u v : Nat)
    (distinctTargets : (x ≤ a ∧ y ≤ b) ∨ (x ≤ b ∧ y ≤ a))
    (ux : u ≤ x) (vy : v ≤ y) : u+v ≤ a+b := by omega

-- Conditional drive work balance telescopes for arbitrarily many contacts.
structure Event where
  field : Int
  mount : Int
  spin : Int
  meter : Int

def paid (xs : List Event) := (xs.map Event.meter).sum
def energy (xs : List Event) :=
  (xs.map Event.field).sum + (xs.map Event.mount).sum + (xs.map Event.spin).sum

theorem ledger (xs : List Event)
    (h : ∀ e ∈ xs, e.meter=e.field+e.mount+e.spin) :
    paid xs = energy xs := by
  induction xs with
  | nil => simp [paid,energy]
  | cons e es ih =>
    have first := h e (by simp)
    have tail := ih (fun y hy => h y (by simp [hy]))
    simp only [paid,energy,List.map_cons,List.sum_cons] at tail ⊢
    omega

theorem meter_change (w u e d : Int) (h : w=e) (g : u=e+d) :
    u-w=d ∧ (w=e+d ↔ d=0) := by omega

theorem no_free_click (w f m spin : Int) (balance : w=f+m+spin)
    (vac : 0 ≤ f) (rest : 0 ≤ m) (click : 0 < spin) : 0 < w := by omega

-- A positive sine is identified from its square on the chosen clock branch.
theorem positive_branch (a b : Int) (ha : 0 < a) (hb : 0 < b)
    (h : a*a=b*b) : a=b := by
  have strict : ∀ x y : Int, 0 < x → x < y → x*x < y*y := by
    intro x y hx hxy
    have hy : 0 < y := by omega
    have h1 := Int.mul_lt_mul_of_pos_left hxy hx
    have h2 := Int.mul_lt_mul_of_pos_right hxy hy
    omega
  by_cases hlt : a < b
  · have := strict a b ha hlt
    omega
  by_cases hgt : b < a
  · have := strict b a hb hgt
    omega
  omega

-- Any record-only prediction is common to both histories. A large enough
-- terminal change cannot be hidden within both error intervals.
theorem bypass (x y p eps : Int) (sep : 2*eps < y-x)
    (fit : x-eps ≤ p ∧ p ≤ x+eps) : ¬(y-eps ≤ p ∧ p ≤ y+eps) := by omega

-- A common conversion requires equal cross-products. This version
-- uses cleared denominators and arbitrary sign of the scale.
theorem phase_obstruction (e f a b k : Int)
    (different : a*f ≠ b*e) (fit : a=k*e) : b ≠ k*f := by
  intro h
  apply different
  rw [fit,h,Int.mul_assoc,Int.mul_assoc,Int.mul_comm e f]

-- The half matter gate is Cayley with parameter 1/256.
-- Two linear equations give its exact action on the dark plane.
theorem dark_half (a b c d : Int)
    (x : 256*(c-a) = -5*(d+b)) (y : 256*(d-b) = c+a) :
    65541*c = 65531*a-2560*b ∧ 65541*d=512*a+65531*b := by
  have p : 256*(256*(c-a)) - 5*(256*(d-b)) = 256*(-5*(d+b))-5*(c+a) := by rw [x,y]
  have q : 256*(256*(d-b)) + 256*(c-a) = 256*(c+a) + -5*(d+b) := by rw [x,y]
  constructor
  · clear x y q
    omega
  · clear x y p
    omega

-- Every word formed by the matter and face layers preserves a silent
-- subspace if each generator's gate preserves it individually.
theorem silent_word {V : Type} (dark : V → Prop) (port : V → Int)
    (silent : ∀ x, dark x → port x = 0)
    (gs : List (V → V)) (stable : ∀ g ∈ gs, ∀ x, dark x → dark (g x))
    (x : V) (hx : dark x) :
    port (gs.foldl (fun v g => g v) x) = 0 := by
  induction gs generalizing x with
  | nil => exact silent x hx
  | cons g gs ih =>
    simp only [List.foldl_cons]
    exact ih (fun f hf => stable f (by simp [hf])) (g x) (stable g (by simp) x hx)

-- Two states related by a matched energy swap conserve any
-- diagonal energy function on these alternatives.
def exchange (b : Bool) := !b

theorem swap_involution (b : Bool) : exchange (exchange b) = b := by
  cases b <;> rfl

theorem swap_energy {α : Type} (H : Bool → α) (equal : H true = H false)
    (b : Bool) : H (exchange b) = H b := by
  cases b
  · exact equal
  · exact equal.symm
end Law0078

namespace Law0078

-- Given equal cosines and a known positive branch, every segment's
-- squared complex marker is identical.  The scale clears denominators.
structure Mark where
  c : Int
  s : Int
  deriving DecidableEq

def doubled (m : Mark) : Mark := ⟨m.c*m.c-m.s*m.s, 2*m.c*m.s⟩

theorem marker_identifies (u v : Mark) (hu : 0 < u.s) (hv : 0 < v.s)
    (norm : u.c*u.c+u.s*u.s=v.c*v.c+v.s*v.s) (read : u.c=v.c) : u=v := by
  rw [read] at norm
  have same := positive_branch u.s v.s hu hv (by omega)
  cases u
  cases v
  simp_all

inductive Matches (rel : Mark → Mark → Prop) : List Mark → List Mark → Prop
  | nil : Matches rel [] []
  | cons {a b : Mark} {as' bs' : List Mark} : rel a b → Matches rel as' bs' →
      Matches rel (a::as') (b::bs')

theorem record_transfer {State : Type} (update : State → Mark → State)
    (a b : List Mark) (init : State)
    (records : Matches (fun u v => u.c=v.c ∧ 0<u.s ∧ 0<v.s ∧
      u.c*u.c+u.s*u.s=v.c*v.c+v.s*v.s) a b) :
    (a.map doubled).foldl update init = (b.map doubled).foldl update init := by
  induction records generalizing init with
  | nil => rfl
  | cons h _ ih =>
    obtain ⟨read,hu,hv,norm⟩ := h
    have same := marker_identifies _ _ hu hv norm read
    simp only [same, List.map_cons, List.foldl_cons]
    apply ih

-- The line rank can only decrease under a modular image.
-- Any displayed minor with invertible denominator and nonzero residue
-- certifies a nonzero integer numerator.
theorem minor_witness (n p inv : Int) (h : (n*inv) % p ≠ 0) : n ≠ 0 := by
  intro he
  subst n
  simp at h

end Law0078
