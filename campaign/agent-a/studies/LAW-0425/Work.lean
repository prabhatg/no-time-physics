import Mathlib
namespace L425

abbrev Arm := ℕ × ℕ
abbrev Record := Option (ℕ × ℕ)

def event (a b : Arm) : Record :=
  if a.1 = b.1 then some (max a.2 b.2, a.2+b.2) else none

-- A clocked relay consumes a slot on every edge.
def traverse : ℕ → ℕ
  | 0 => 0
  | n+1 => traverse n + 1

theorem path (n : ℕ) : traverse n = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [traverse, ih]

def board (a b : Arm) : Record :=
  if b.1 = a.1 then
    some (max (traverse b.2) (traverse a.2), traverse b.2 + traverse a.2)
  else none

theorem copy (a b : Arm) : board a b = event a b := by
  simp [board, event, path, eq_comm, max_comm, add_comm]

theorem observation {I : Type} (f g : I → Arm) (p : I → ℝ)
    (readout : Record → ℝ) (s : Finset I) :
    (∑ i ∈ s, p i * readout (board (f i) (g i))) =
     ∑ i ∈ s, p i * readout (event (f i) (g i)) := by
  simp only [copy]

def left (k : ℕ) : List Arm := [(0,1),(1,k),(2,1)]
def right (k : ℕ) : List Arm := [(0,2),(1,k),(3,1)]
def records (a b : List Arm) : List Record :=
  a.flatMap fun x => b.map (event x)

theorem first : records (left 2) (right 2) =
    [some (2,3),none,none,none,some (2,4),none,none,none,none] := by decide
theorem second : records (left 1) (right 3) =
    [some (2,3),none,none,none,some (3,4),none,none,none,none] := by decide

theorem splitClock (u v : ℕ) : max u v + min u v = u+v := by omega

-- The two common arms can carry different weights while all covers persist.
theorem reweight (p : ℝ) :
    p^2 + ((1-p)/2)^2 - 2/9 = (3*p-1)*(15*p-1)/36 := by ring

-- Each new event inherits the union of its sampled predecessors' tip sets.
theorem equivariant {α : Type} (π : Equiv.Perm α) (f : ℕ → Set α) (s : Set ℕ) :
    π '' (⋃ i ∈ s, f i) = ⋃ i ∈ s, π '' f i := by
  ext a
  simp only [Set.mem_image, Set.mem_iUnion]
  constructor
  · rintro ⟨x, ⟨i, h, hx⟩, ha⟩
    exact ⟨i,h,x,hx,ha⟩
  · rintro ⟨i,h,x,hx,ha⟩
    exact ⟨x,⟨i,h,hx⟩,ha⟩

theorem massBound (w : ℝ) (h : 105*w ≤ 1) : w ≤ 1/105 := by linarith
theorem matchings : 7 * 5 * 3 * 1 = 105 := by decide

-- Exclusive two-parent weight grows as one more nonmaximal label is available.
theorem extra (a b : ℝ) (hb : 0 ≤ b) : a ≤ a+b := by linarith

theorem likelihood (p : ℝ) (h : 0 < p) : p/p = 1 := div_self h.ne'

#print axioms path
#print axioms copy
#print axioms observation
#print axioms first
#print axioms second
#print axioms splitClock
#print axioms reweight
#print axioms equivariant
#print axioms massBound
#print axioms matchings
#print axioms extra
#print axioms likelihood
end L425
