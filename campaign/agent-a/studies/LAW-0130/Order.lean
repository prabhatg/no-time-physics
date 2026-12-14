import Std
namespace Order

-- Ratio r = v/q. Same q multiplies the two lengths when clearing denominators.
theorem bShort (v q : Int) (p : q>0) (slow : 1000*v≥959*q) :
    5*11*q < 58*v := by omega

theorem aShort (v q : Int) (p : q>0) (fast : 100*v≤104*q) :
    57*v < 5*12*q := by omega

theorem bothOrders (v q : Int) (p : q>0)
    (slow : 1000*v≥959*q) (fast : 100*v≤104*q) :
    55*q+2*v<60*v ∧ 55*v+2*v<60*q := by
  have := bShort v q p slow
  have := aShort v q p fast
  omega

theorem vacuum (a b d : Int) (short : a≤11*d) (long : b≥12*d)
    (p : d>0) (x y : Int) (h : 5*(x-y)≤2*d) : a+x<b+y := by omega

theorem commonOffset (a b s : Int) : a+s<b+s ↔ a<b := by omega

theorem bothDelay (short long : Int) (p : short=11 ∨ short=10)
    (h : short+long=23) (r : short+2>long) : short=11 := by omega

theorem worstCollision (j a b t : Int) (p : t>0)
    (delay : j≥15*t) (detour : a≤10*t) (noise : b≤4*t) :
    j-a-b≥t ∧ j-a-b>0 := by omega

theorem critical (k q : Int) : (∀ d : Int, -q≤d → 3*k+4*d>0) ↔ 3*k>4*q := by
  constructor
  · intro h; have := h (-q) (by omega); omega
  · intro h d hd; omega

-- s, l are delay bits of the short and long ports. d=true delays the long port.
def wins (s l d : Bool) : Bool :=
  decide (2*s.toNat < 1+2*d.toNat+2*l.toNat)

theorem wrongIff (s l d : Bool) : wins s l d=false ↔ s=true ∧ l=false ∧ d=false := by
  cases s <;> cases l <;> cases d <;> decide

theorem parityProtects (s l d : Bool) (even : xor (xor s l) d=false) : wins s l d=true := by
  cases s <;> cases l <;> cases d <;> first | rfl | contradiction

theorem samePairs (x y p : Bool) : ∃ z : Bool, xor (xor x y) z=p ∧ ∀ w, xor (xor x y) w=p → w=z := by
  refine ⟨xor (xor x y) p, ?_, ?_⟩
  · cases x <;> cases y <;> cases p <;> decide
  · intro z h
    cases x <;> cases y <;> cases z <;> cases p <;> first | rfl | contradiction

theorem noCertainForecast {α : Type} (f : α → Bool) (x y : α)
    (same : x=y) (a b : Bool) (opposed : a≠b) : f x≠a ∨ f y≠b := by
  subst y
  by_cases h : f x=a
  · exact Or.inr (by rwa [h])
  · exact Or.inl h

theorem minimax (p q : Int) (u : p+q=100) : p≤50 ∨ q≤50 := by omega

def put (s : Option Bool) (x : Bool) := s.or (some x)
theorem firstPersists (a : Bool) (l : List Bool) :
    l.foldl put (some a)=some a := by
  induction l with
  | nil => rfl
  | cons x xs ih => exact ih

theorem writeCausal (a : Bool) (l : List Bool) :
    (a::l).foldl put none=some a := firstPersists a l

theorem ledger (w e m : Nat) (t : w+e+m=100000000)
    (v : m=26097220) (h : w=3*e) : w=55427085 ∧ e=18475695 := by omega

#print axioms bShort
#print axioms aShort
#print axioms bothOrders
#print axioms vacuum
#print axioms commonOffset
#print axioms bothDelay
#print axioms worstCollision
#print axioms critical
#print axioms wrongIff
#print axioms parityProtects
#print axioms samePairs
#print axioms noCertainForecast
#print axioms minimax
#print axioms firstPersists
#print axioms writeCausal
#print axioms ledger
end Order
