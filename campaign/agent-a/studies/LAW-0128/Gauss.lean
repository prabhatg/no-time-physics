import Std
namespace Gauss

def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

theorem telescope (E : Nat → Int) (n : Nat) :
    total (fun j => E (j+1)-E j) n = E n - E 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total,ih]; omega

theorem closedSector (E q : Nat → Int) (n : Nat)
    (localLaw : ∀ j, q j = E (j+1)-E j) (ends : E n = E 0) :
    total q n = 0 := by
  rw [funext localLaw,telescope,ends]; omega

theorem uniform (E : Nat → Int) (n : Nat)
    (noSource : ∀ i, i<n → E (i+1)=E i) : E n=E 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [noSource n (by omega)]
    exact ih (fun i h => noSource i (by omega))

def sign (s : Int) := s=1 ∨ s= -1
def cap (a : Int) := -1≤a ∧ a≤1

theorem saturate (w d s : Int) (sw : cap w) (sd : cap d)
    (b : sign s) (balance : w+d+2*s=0) : w= -s ∧ d= -s := by
  unfold cap at *
  rcases b with h|h <;> omega

theorem token (E q : Nat → Int) (n : Nat) (w d s : Int) (sw : cap w) (sd : cap d)
    (b : sign s) (localLaw : ∀ j, q j = E (j+1)-E j) (ends : E n=E 0)
    (book : total q n=w+d+2*s) : w= -s ∧ d= -s := by
  exact saturate w d s sw sd b (book.symm.trans (closedSector E q n localLaw ends))

theorem neutralPairs (w d s a b : Int) (sw : cap w) (sd : cap d)
    (sg : sign s) (pair : a+b=0) (h : w+d+2*s+a+b=0) : w= -s ∧ d= -s :=
  saturate w d s sw sd sg (by omega)

theorem noTwo (w d s : Int) (sw : cap w) (sd : cap d) (sg : sign s) :
    w+d+4*s ≠ 0 := by
  unfold cap at *
  rcases sg with h|h <;> omega

theorem moduloFive (w d s k : Int) (sw : cap w) (sd : cap d) (sg : sign s)
    (h : w+d+2*s=5*k) : w= -s ∧ d= -s := by
  apply saturate w d s sw sd sg
  unfold cap at *
  rcases sg with h'|h' <;> omega

theorem noAlias (x n k : Int) (hi : x<n) (lo : -n<x) (h : x=n*k) : x=0 := by
  have p : 0≤n := by omega
  by_cases z : k=0
  · simp [z] at h; exact h
  by_cases g : k>0
  · have := Int.mul_le_mul_of_nonneg_left (show 1≤k by omega) p
    rw [Int.mul_one] at this; omega
  · have := Int.mul_le_mul_of_nonneg_left (show k≤ -1 by omega) p
    simp only [Int.mul_neg,Int.mul_one] at this; omega

theorem edgePreserves (left right u v c : Int)
    (l : u=left) (r : v=right) :
    u-c=left-c ∧ v+c=right+c := by omega

theorem validBeforeRelease (a h i j : Nat) (val : a<i ∧ i≤a+h)
    (step : j≤i+1) (flight : a+h+1<j) : False := by omega

theorem hidden (s : Int) (b : sign s) :
    cap (-s) ∧ -s+0+ -s+2*s=0 ∧ 0≠ -s := by
  unfold cap
  rcases b with h|h <;> omega

theorem routes (r f w d : Nat) (first : r+f=1) (second : w+d=1) :
    r+f+w+d=2 := by omega
end Gauss
#print axioms Gauss.telescope
#print axioms Gauss.closedSector
#print axioms Gauss.uniform
#print axioms Gauss.saturate
#print axioms Gauss.token
#print axioms Gauss.neutralPairs
#print axioms Gauss.noTwo
#print axioms Gauss.moduloFive
#print axioms Gauss.noAlias
#print axioms Gauss.edgePreserves
#print axioms Gauss.validBeforeRelease
#print axioms Gauss.hidden
#print axioms Gauss.routes
