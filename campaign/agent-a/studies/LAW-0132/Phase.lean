import Std
namespace Phase

-- Real-valued arguments are analytical. These are the finite identities.
def legal (s : Int) := 0≤s ∧ s≤15
def edge (s t : Int) := legal s ∧ legal t ∧ (t=s+5 ∨ t=s-3)
def weight (s : Int) := if s=3 then -1 else (5*s)%8

theorem residue (s t : Int) (e : edge s t) : (5*t)%8=(5*s+1)%8 := by
  unfold edge legal at e; omega
theorem predecessor (s : Int) (e : edge s 3) : s=6 := by
  unfold edge legal at e; omega
theorem bounds (s : Int) : -1≤weight s ∧ weight s≤7 := by
  unfold weight; split <;> omega
theorem seven (s : Int) (e : legal s) (h : weight s=7) : s=11 := by
  unfold weight at h; unfold legal at e; split at h <;> omega
theorem switch (s t a b : Int) (x : edge s t) (y : edge a b)
    (different : s≠a) (same : s%8=a%8) (still : t≠b) :
    s/8=t/8 ∧ a/8=b/8 := by
  unfold edge legal at x y; omega

theorem forcedStay (s t : Int) (p : legal s) (a : edge s t)
    (h : weight s=7) : s/8=t/8 := by
  have := seven s p h
  unfold edge legal at a; omega

-- Hypotheses supplied by bounded run argument for consecutive equal-stock pairs
theorem sharpGap (s t n d : Int) (m : n≥8) (div : n%8=0)
    (_ds : 1≤d) (bound : d≤n+1) (r : (5*s+d)%8=(5*t)%8)
    (forced : t=3 → d=1 ∧ s=6) (last : d=n+1 → weight s≠7) :
    d≤n+weight t-weight s := by
  unfold weight at *
  by_cases h : t=3
  · obtain ⟨hd,hs⟩ := forced h
    simp [h,hs,hd]; omega
  · simp only [if_neg h]; split <;> omega

inductive Chain (n : Int) : Int → Int → Nat → Int → Prop where
  | empty (s : Int) : Chain n s s 0 0
  | cons {s t u k total d} : d≤n+weight t-weight s → Chain n t u k total →
      Chain n s u (k+1) (d+total)
theorem sumGaps {n s t l : Int} {k : Nat} (h : Chain n s t k l) :
    l≤k*n+weight t-weight s := by
  induction h with
  | empty => simp
  | cons _ _ ih =>
    simp only [Int.natCast_add,Int.natCast_one,Int.add_mul,Int.one_mul]; omega

theorem closed {n s l : Int} {k : Nat} (h : Chain n s s k l) :
    l≤k*n := by have := sumGaps h; omega

theorem nonzero (s t a n : Int) (hs : legal s) (ht : legal t)
    (eq : t=s+40*n-8*a) : (a=5*n ↔ s=t) ∧ (a=5*n-1 ∨ a=5*n ∨ a=5*n+1) := by
  unfold legal at hs ht; omega

-- Factor survives even when the stock is hidden, after the clipping term vanishes.
theorem reflect (l h : Int) : max 0 (l+5-8*h)≥l+5-8*h := by omega

theorem noClip (l : List Int) (p : ∀ x∈l, 0≤x) (h : l.sum=0) : ∀ x∈l, x=0 := by
  have nn : ∀ a : List Int, (∀ j∈a, 0≤j) → 0≤a.sum := by
    intro a
    induction a with
    | nil => simp
    | cons i a ih =>
      intro h
      have := ih (fun j hj => h j (by simp [hj]))
      have := h i (by simp)
      simp only [List.sum_cons]; omega
  induction l with
  | nil => simp
  | cons i l ih =>
    have pl : ∀ j∈l, 0≤j := fun j hj => p j (by simp [hj])
    have := nn l pl
    have := p i (by simp)
    simp only [List.sum_cons] at h
    intro x hx
    rcases List.mem_cons.mp hx with hxi|hxl
    · omega
    · exact ih pl (by omega) x hxl

theorem shift (s t h : Int) (eq : t=s+5-8*h) : (t-s)%8=5 := by omega
theorem majorityFlip (a : Int) (p : a>0) : 5*a>3*a ∧ 5*a<2*(3*a) := by omega

theorem pressure (a k : Int) (m : 39≤k) (n : k≤41) (h : a=27*(64+k)) :
    2781≤a ∧ a≤2835 := by omega

theorem stockPhase (s t : Int) (h : 0≤s ∧ s≤15)
    (j : 0≤t ∧ t≤15) (p : s%8=t%8) : t=s ∨ t=s-8 ∨ t=s+8 := by omega

#print axioms residue
#print axioms predecessor
#print axioms bounds
#print axioms seven
#print axioms switch
#print axioms forcedStay
#print axioms sharpGap
#print axioms sumGaps
#print axioms closed
#print axioms nonzero
#print axioms reflect
#print axioms noClip
#print axioms shift
#print axioms majorityFlip
#print axioms pressure
#print axioms stockPhase
end Phase
