import Std
open Std.Internal
namespace Memory
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

-- W=1/X in integer subunits. Each tag contributes dp times a range of W.
structure Tag where
  lo : Nat
  hi : Nat
  dp : Nat
  area : Nat
def valid (n : Nat) (x : Tag) :=
  x.lo*x.dp≤x.area ∧ x.area≤x.hi*x.dp ∧ x.hi≤x.lo+n
def total (f : Tag → Nat) (l : List Tag) := (l.map f).sum
def lower := total fun x => x.lo*x.dp
def upper := total fun x => x.hi*x.dp
theorem oneGap (x : Tag) (n : Nat) (h : valid n x) :
    x.hi*x.dp ≤ x.lo*x.dp+n*x.dp := by
  rw [← Nat.add_mul]; exact Nat.mul_le_mul_right x.dp h.2.2
theorem cover (l : List Tag) (n : Nat) (h : ∀ x∈l,valid n x) :
    lower l≤total Tag.area l ∧ total Tag.area l≤upper l := by
  induction l with
  | nil => decide
  | cons x l ih =>
    have u := h x (by simp)
    have v := ih (fun y p => h y (by simp [p]))
    exact ⟨Nat.add_le_add u.1 v.1,Nat.add_le_add u.2.1 v.2⟩
theorem mesh (l : List Tag) (n : Nat) (h : ∀ x∈l,valid n x) :
    upper l≤lower l+n*total Tag.dp l := by
  induction l with
  | nil => simp [lower,upper,total]
  | cons x l ih =>
    have u := oneGap x n (h x (by simp))
    have v := ih (fun y p => h y (by simp [p]))
    simp [lower,upper,total] at *
    rw [Nat.mul_add]; omega
theorem low (l : List Tag) (n t : Nat) (h : ∀ x∈l, valid n x)
    (p : upper l<t) : total Tag.area l<t := Nat.lt_of_le_of_lt (cover l n h).2 p
theorem high (l : List Tag) (n t : Nat) (h : ∀ x∈l, valid n x)
    (p : t<lower l) : t<total Tag.area l := Nat.lt_of_lt_of_le p (cover l n h).1


-- Explicit rational, fixed-width optical elements. Stored pair = (X,X').
def drift (r : Rat × Rat) : Rat × Rat := (r.1+r.2,r.2)
def lens (x : Rat) (r : Rat × Rat) := (r.1,r.2-x*r.1)
def train (a b c d : Rat) (r : Rat × Rat) :=
  lens d (drift (lens c (drift (lens b (drift (lens a r))))))
def left := train 0 (1/4) 0 (1/10)
def right := train (4/75) (1/8) (2/15) (1/20)
theorem rayOne : left (1,0)=(1/2,-3/10) ∧ right (1,0)=left (1,0) := by decide
theorem rayTwo : left (0,1)=(5/2,1/2) ∧ right (0,1)=left (0,1) := by decide
theorem tap : (drift (lens 0 (1,0))).1=1 ∧ (drift (lens (4/75) (1,0))).1=71/75 := by decide
theorem opposite : (1:Rat)/4+1/10<71/200 ∧ (71:Rat)/200 < 4/75+1/8+2/15+1/20 := by decide
theorem noDeterministic (f : Rat × Rat → Bool) :
    ¬(f (left (1,0))=false ∧ f (right (1,0))=true) := by
  rw [rayOne.2]; simp
theorem randomized (n s : Nat) (h : s≤n) :
    2*s≤n ∨ 2*(n-s)≤n := by omega
theorem blindCompletion (a b t d : Int) (h : a<t) (j : t<b)
    (p : d=a ∨ d=b) : d≠t := by omega
theorem ordering (exit arm prior : Int) (h : prior≤exit) (j : exit<arm) :
    ¬ arm≤prior := by omega

-- Milliradian guards. Milliscale P is the measured slope, U the width.
theorem highGuard (P : Int) (h : 573≤P) : 550≤3*(P-1)-1065-20 := by omega
theorem lowGuard (P U : Int) (h : P≤89) (j : 955≤U) :
    3000*(P+1)≤(1065-20-550)*(U-1) := by omega
theorem upperGuard (P U : Int) (h : P≤574) (j : U≥696) :
    3000*(P+1)≤(2550+1065-20)*(U-1) := by omega
theorem sineMargin : (55:Rat)/100-55*55*55/(6*100*100*100)>1/2 := by decide
theorem supplement : (314:Rat)/100-255/100>55/100 := by decide
theorem score (s n : Int) (h : 2*s≥n) : 4*(n+s)≥3*(2*n) := by omega

#print axioms oneGap
#print axioms cover
#print axioms mesh
#print axioms low
#print axioms high
#print axioms rayOne
#print axioms rayTwo
#print axioms tap
#print axioms opposite
#print axioms noDeterministic
#print axioms randomized
#print axioms blindCompletion
#print axioms ordering
#print axioms highGuard
#print axioms lowGuard
#print axioms upperGuard
#print axioms sineMargin
#print axioms supplement
#print axioms score
end Memory
