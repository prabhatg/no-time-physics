import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Coincidence

def flag (A : List Nat) (j : Nat) : Nat :=
  if A.contains (j%12) then 1 else 0

def pair (A : List Nat) (r : Nat) : Nat :=
  (A.map fun j => flag A (j+r)).sum

def hit (A : List Nat) : Nat :=
  (A.map fun j => (flag A (j+1)+flag A (j+2))*flag A (j+3)).sum

def ringA := [0,1,4,6]
def ringB := [0,1,3,7]

set_option maxRecDepth 12000 in
theorem pair_match :
  (List.range 12).map (pair ringA) = (List.range 12).map (pair ringB) := by decide

theorem triple_split : hit ringA = 0 ∧ hit ringB = 1 := by decide
theorem erasure (a b c : ℕ) (x : c+a=4) (y : c+b=4) : a=b := by omega

theorem pair_impossible (F : List Nat → Nat) :
    ¬ (F ((List.range 12).map (pair ringA))=0 ∧
       F ((List.range 12).map (pair ringB))=1) := by
  intro h
  rw [pair_match] at h
  omega

theorem scalarDelay (ρ κ s : ℝ) (h : ρ*κ=1) : ρ*(s*κ)=s := by
  linear_combination s*h

theorem period (x a : ℝ) :
    (x+a)+(x-a)=2*x := by ring

theorem arcTriple (x a : ℝ) :
    ((x+a)+(x-a)+(x+a))/2=3*x/2+a/2 := by ring

theorem gate (x a : ℝ) (ha : a>0) :
    3*x/2-a/2<3*x/2 ∧ 3*x/2<3*x/2+a/2 := by constructor <;> linarith

theorem shortest (x a : ℝ) (ha : 7*a<x) :
    3*(x+a)<4*(x-a) := by linarith

theorem commonCone (p q r : ℝ) :
    (∃ u, u-p≤r ∧ q-u≤r) ↔ q-p≤2*r := by
  constructor
  · rintro ⟨u,h1,h2⟩
    linarith
  · intro h1
    exact ⟨(p+q)/2, by linarith, by linarith⟩

theorem monitor (s : ℝ) (p : s*(102/100)=1) : s<995/1000 := by linarith
theorem opposing (s : ℝ) (p : s*(98/100)=1) : s>1005/1000 := by linarith

theorem midpoint (b : ℝ) : b^2+b^2=(2*b)^2/2 := by ring
theorem threshold (x y : ℝ) (h : y≤0.9975) (d : x≤y+0.00178125) :
    x<0.9998*(1-0.0002) := by linarith

theorem limit (x y : ℝ) (h : y≥1.0025) (d : x≥y-0.00178125) :
    x>1.0002*(1+0.0002) := by linarith

theorem metric (a b u v : ℝ) (h : a*b=1) :
    (a*u)*(b*v)=u*v := by linear_combination u*v*h

#print axioms pair_match
#print axioms triple_split
#print axioms erasure
#print axioms pair_impossible
#print axioms scalarDelay
#print axioms period
#print axioms arcTriple
#print axioms gate
#print axioms shortest
#print axioms commonCone
#print axioms monitor
#print axioms opposing
#print axioms midpoint
#print axioms threshold
#print axioms limit
#print axioms metric
end Coincidence
