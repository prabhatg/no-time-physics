import Std
namespace Signals

-- All time comparisons use scaled integers. n corresponds to one quarter unit.
theorem front (n a b j : Int) (p : 0<n) (df : -n≤a-b) (dg : a-b≤n)
    (lo : -n≤j) (hi : j≤n) :
    (a+9*n+j < b+12*n) ∧ (b+6*n < a+9*n+j) := by omega

theorem tap (n j : Int) (p : 0<n) (lo : -n≤j) (hi : j≤n) :
    6*n+j<9*n ∧ 9*n<12*n+j := by omega

theorem common (a b j : Int) : a+j<b+j ↔ a<b := by omega

theorem interference (n a b : Int) (p : 0<n) (same : a+b=0) :
    (a+b)*(a+b)<n := by rw [same,Int.zero_mul]; omega

theorem composed (k : Int) (l : List Int) :
    (l.map (fun x => k*x)).sum=k*l.sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.map_cons,List.sum_cons,ih,Int.mul_add]

theorem symmetric (a b k : Int) : a*(k*b)=b*(k*a) := by
  rw [Int.mul_left_comm a k,Int.mul_left_comm b k,Int.mul_comm a b]

theorem traceBudget (k g : Int) (l : List Int) :
    (l.map (fun x => (k*g)*x)).sum=g*(k*l.sum) := by
  rw [composed,Int.mul_assoc,Int.mul_left_comm k g]

-- Probe near x=18. n is one sixth of a length. y-offset in [-1/2,19/6].
def overlap (u t w : Int) := max 0 (min w (54*u-t) - max 0 (-t))

theorem low (u t : Int) (l : -3*u≤t) (h : t≤19*u) :
    9*u≤overlap u t (12*u) ∧ overlap u t (12*u)≤12*u := by
  unfold overlap; omega

theorem high (u t : Int) (l : -3*u≤t) (h : t≤19*u) :
    35*u≤overlap u t (48*u) ∧ overlap u t (48*u)≤48*u := by
  unfold overlap; omega

theorem resolved (u t e : Int) (p : u>0) (l : -3*u≤t) (h : t≤19*u)
    (el : -10*u≤e) (eh : e≤10*u) :
    overlap u t (12*u)+e<24*u ∧ 24*u<overlap u t (48*u)+e := by
  have := low u t l h
  have := high u t l h
  omega

theorem spare (x : Int) (f : x=2 ∨ x=8) : x+(8-x)=8 ∧ 0≤8-x := by omega

theorem reachable (d g t : Int) (dmax : d≤1) (gmax : g≤12)
    (tmin : 112≤t) : d+16+g+8+16<t := by omega

theorem tracking (s r x a b t : Int)
    (labels : s-a=2*x+r-b) (clock : t=x+r+a) : t-(s-x)=b := by omega

def bit (b : Bool) : Int := if b then 1 else 0
def gap (h d x y : Bool) : Int :=
    3*(2*bit h-1)+1-2*bit d+3*(bit y-bit x)
def correct (h d x y : Bool) := decide ((2*bit h-1)*gap h d x y>0)

theorem failureIff (h d x y : Bool) :
    correct h d x y=false ↔ h=d ∧ x=h ∧ y=(!h) := by
  cases h <;> cases d <;> cases x <;> cases y <;> decide

theorem even (h d x y : Bool) (p : xor (xor h d) (xor x y)=false) :
    correct h d x y=true := by
  cases h <;> cases d <;> cases x <;> cases y <;> first | rfl | contradiction

theorem hidden (h d x p : Bool) :
    ∃ y, xor (xor h d) (xor x y)=p ∧ ∀ z, xor (xor h d) (xor x z)=p → z=y := by
  refine ⟨xor x (xor (xor h d) p), ?_, ?_⟩
  · cases h <;> cases d <;> cases x <;> cases p <;> decide
  · intro z q
    cases h <;> cases d <;> cases x <;> cases p <;> cases z <;> first | rfl | contradiction

def click (l : Option Bool) (b : Bool) := l.or (some b)
theorem latch (b : Bool) (xs : List Bool) : xs.foldl click (some b)=some b := by
  induction xs with
  | nil => rfl
  | cons a ys ih => exact ih
theorem commit (b : Bool) (xs : List Bool) : (b::xs).foldl click none=some b :=
  latch b xs

theorem indistinguishable {α : Type} (f : α → Bool) (a b : α)
    (m : a=b) (y : Bool) : f a=y → f b≠(!y) := by
  intro h
  rw [←m,h]
  cases y <;> decide

#print axioms front
#print axioms tap
#print axioms common
#print axioms interference
#print axioms composed
#print axioms symmetric
#print axioms traceBudget
#print axioms low
#print axioms high
#print axioms resolved
#print axioms spare
#print axioms reachable
#print axioms tracking
#print axioms failureIff
#print axioms even
#print axioms hidden
#print axioms latch
#print axioms commit
#print axioms indistinguishable
end Signals
