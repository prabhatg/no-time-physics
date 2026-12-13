import Std
open Std.Internal
namespace Threshold
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

-- Exact coefficient comparison for the two product expansions.
def parityWeight (j : Nat) : Int :=
  if j%2=1 then 2*(j:Int) else -2*(j:Int)
def oddWeight (j : Nat) : Int :=
  if j%2=1 then 4*(j:Int) else 0
theorem oddOnly (j : Nat) : parityWeight j+2*(j:Int)=oddWeight j := by
  unfold parityWeight oddWeight; split <;> omega
theorem noEven (j : Nat) (h : j%2=0) : oddWeight j=0 := by
  unfold oddWeight; split <;> omega
theorem positiveOdd (j : Nat) (h : j%2=1) : oddWeight j>0 := by
  unfold oddWeight; split <;> omega
def closedSum (l : List Nat) : Int := (l.map oddWeight).sum
theorem nonneg (l : List Nat) : 0≤closedSum l := by
  induction l with
  | nil => decide
  | cons j l ih =>
    have h : 0≤oddWeight j := by unfold oddWeight; split <;> omega
    change 0≤oddWeight j + closedSum l
    omega
theorem unitDivisor (l : List Nat) : 4≤closedSum (1::l) := by
  change 4≤4+closedSum l
  have h := nonneg l
  omega
theorem second : closedSum [1,2]=4 ∧ closedSum [1,2]≠8 := by decide
theorem sixth : closedSum [1,2,3,6]=16 := by decide

-- Positive weighted finite comparisons, no claim about improper integration.
def mass (l : List (Nat × Nat × Nat)) (side : Bool) : Nat :=
  (l.map fun (w,a,b) => w*(if side then a else b)).sum
theorem compareSum (l : List (Nat × Nat × Nat))
    (h : ∀ x ∈ l, x.2.1 ≤ x.2.2) : mass l true ≤ mass l false := by
  induction l with
  | nil => decide
  | cons x l ih =>
    obtain ⟨w,a,b⟩ := x
    exact Nat.add_le_add (Nat.mul_le_mul_left w (h (w,a,b) (by simp)))
      (ih (fun x hx => h x (by simp [hx])))
theorem strict (w a b : Nat) (l : List (Nat × Nat × Nat))
    (hw : 0<w) (hab : a<b) (h : ∀ x ∈ l, x.2.1 ≤ x.2.2) :
    mass ((w,a,b)::l) true < mass ((w,a,b)::l) false := by
  exact Nat.add_lt_add_of_lt_of_le (Nat.mul_lt_mul_of_pos_left hab hw) (compareSum l h)

def upper (x : Rat) := 24*(22/7 : Rat)*
  (x*(1+4*x+x*x)/((1-x)*(1-x)*(1-x)*(1-x))-6*x*x)
theorem derivativeMargin : upper (1/23) < 376/100 ∧ (376:Rat)/100 < 4 := by decide
-- Partial series lower bound on exp(pi), using 3.14 < pi.
def taylor (x : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => x*taylor x n / ((Int.ofNat (n+1) : Rat))
theorem nome : (23:Rat) < ((List.range 11).map (taylor (314/100))).sum := by decide
def lag (p : Rat) := 1048576 / (100*400*12*p)
theorem turns : 695/1000 < lag (22/7) ∧ lag (314/100) < 696/1000 := by decide
theorem retained : (695:Rat)/16000 > 2*(2/100) := by decide
theorem pair : (4:Rat)*696/1000 < 3 := by decide

#print axioms oddOnly
#print axioms noEven
#print axioms positiveOdd
#print axioms nonneg
#print axioms unitDivisor
#print axioms second
#print axioms sixth
#print axioms compareSum
#print axioms strict
#print axioms derivativeMargin
#print axioms nome
#print axioms turns
#print axioms retained
#print axioms pair
end Threshold
