import Std
namespace Port
variable {A X Y O : Type}
-- Actions can include arbitrary controls selected from the observable history.
def run (step : X → A → X) (x : X) (l : List A) := List.foldl step x l

theorem intertwine (f : X → A → X) (g : Y → A → Y) (w : X → Y)
    (h : ∀ x a, w (f x a) = g (w x) a) (x : X) (l : List A) :
    w (run f x l) = run g (w x) l := by
  induction l generalizing x with
  | nil => rfl
  | cons a l ih => exact (ih (f x a)).trans (by rw [h]; rfl)

def trace (f : X → A → X) (read : X → O) (policy : List O → A)
    (x : X) (past : List O) : Nat → List O
  | 0 => past
  | n+1 => let hist := read x :: past
           trace f read policy (f x (policy hist)) hist n

theorem adaptive (f : X → A → X) (g : Y → A → Y) (w : X → Y)
    (h : ∀ x a, w (f x a) = g (w x) a)
    (s : X → O) (t : Y → O) (vis : ∀ x, s x = t (w x))
    (u : List O → A) (x : X) (p : List O) (n : Nat) :
    trace f s u x p n = trace g t u (w x) p n := by
  induction n generalizing x p with
  | zero => rfl
  | succ n ih =>
    rw [trace,trace]
    simp only [vis,← h]
    exact ih _ _

theorem unidentifiable (s : X → O) (t : Y → O) (x : X) (y : Y)
    (obs : s x = t y) (p q : Bool) (ne : p ≠ q) (judge : O → Bool) :
    judge (s x) ≠ p ∨ judge (t y) ≠ q := by
  rw [obs]
  by_cases h : judge (t y) = p
  · exact Or.inr (h ▸ ne)
  · exact Or.inl h

def swap (x : Bool × Bool × Bool) := (x.1,x.2.2,x.2.1)
theorem involution (x : Bool × Bool × Bool) : swap (swap x) = x := rfl
theorem sameDump (x : Bool × Bool × Bool) : (swap x).1 = x.1 := rfl
theorem sameLaunch : swap (false,true,true) = (false,true,true) := rfl
theorem namedFeed : (swap (true,false,true)).2.1 ≠ (true,false,true).2.1 := by decide

def mark (a m flag : Bool) := flag ^^ (a == m)
theorem undo (a m f : Bool) : mark a m (mark a m f) = f := by
  cases a <;> cases m <;> cases f <;> decide
theorem signed (a m : Bool) : mark a m false = true ↔ a=m := by
  cases a <;> cases m <;> decide
theorem blindSpot (a m : Bool) : mark a m false = mark (!a) (!m) false := by
  cases a <;> cases m <;> decide

theorem oneSector (f d : Nat) (h : f+d=1) : f=1-d := by omega
theorem twoFeeds (f g d : Nat) (h : f+g+d=2) (a : d=1) : f+g=1 := by omega

theorem routes (a b c d e : Nat) (x : a+b=e) (y : c+d=e)
    (z : a+c=e) : b=c ∧ a=d ∧ b+d=e := by omega
theorem collision (received returned : Nat) (limited : received≤1)
    (total : received+returned=2) : 1≤returned := by omega
theorem bank (encode : X → Y × O) (rev : ∀ x y,encode x = encode y → x=y)
    (blank : ∀ x y,(encode x).1=(encode y).1) (x y : X)
    (eq : (encode x).2=(encode y).2) : x=y :=
  rev x y (Prod.ext (blank x y) eq)
end Port
#print axioms Port.intertwine
#print axioms Port.adaptive
#print axioms Port.unidentifiable
#print axioms Port.involution
#print axioms Port.sameDump
#print axioms Port.sameLaunch
#print axioms Port.namedFeed
#print axioms Port.undo
#print axioms Port.signed
#print axioms Port.blindSpot
#print axioms Port.oneSector
#print axioms Port.twoFeeds
#print axioms Port.routes
#print axioms Port.collision
#print axioms Port.bank
