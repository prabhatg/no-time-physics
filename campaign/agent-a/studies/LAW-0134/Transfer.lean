import Std
namespace Transfer

-- Energies in arbitrary integer subunits. A carrying packet moves across the cut once.
def left (a : Int) (currents : List Int) : Int := a - currents.sum
def gross (currents : List Int) : Int := (currents.map Int.natAbs).sum

theorem compose (a : Int) (u v : List Int) :
    left a (u++v) = left (left a u) v := by
  have k : (u++v).sum = u.sum + v.sum := by
    induction u with
    | nil => simp
    | cons h t ih => simp only [List.cons_append,List.sum_cons,ih]; omega
  simp only [left,k]
  omega

theorem ledger (a b : Int) (u : List Int) :
    left a u + (b+u.sum)=a+b := by unfold left; omega

theorem singlePass (a b : Int) : left a [-b,a]=b := by simp [left]; omega
theorem doublePass (a b : Int) : left a [-b,a,-a,b]=a := by simp [left]; omega
theorem observable (a b : Int) (p : 0 ≤ a) (q : 0 ≤ b) :
    gross [-b,a,-a,b] = 2*(a+b) := by
  simp [gross]
  omega

theorem blind (a : Int) (p : 0 < a) :
    left a [-a,a,-a,a] = left a [] ∧ gross [-a,a,-a,a] > gross [] := by
  have k := observable a a (by omega) (by omega)
  rw [doublePass,k]
  simp [left,gross]
  omega

theorem direction (a b : Int) : 2*b-2*a=0 ↔ b=a := by omega
theorem phaseGuard {a b : Int} (h : a-b=8 ∨ b-a=8) (x y : Int)
    (i : -1 ≤ x-a ∧ x-a ≤ 1) (j : -1 ≤ y-b ∧ y-b ≤ 1) :
    x ≠ y := by omega

-- Timing bounds in half units at optical position 6.
theorem noOverlap {r l : Int} (p : 1 ≤ r ∧ r ≤ 2) (q : 1 ≤ l ∧ l ≤ 2) :
    12+4 < 36+l-4 ∧ 36+l+4 < 140+l+r-4 ∧ 140+l+r+4 < 164+2*r+l-4 := by omega

theorem commonTerm {x a b : Int} : a+x=b+x ↔ a=b := by omega
theorem birefringent {q t : Int} (h : 0 < q) : 4*q+t < 7*q+t := by omega

-- A,B,C denote a L_a, b L_b, m L_m in common rational subunits.
def residual (A B C : Int) : Int := A+B-2*C
theorem singleInvariant (d : Int) : residual (2*d) (2*d) (2*d)=0 := by
  unfold residual
  omega
theorem pureQuartic (f : Int) : residual 0 0 (4*f) = -8*f := by
  unfold residual
  omega
theorem volumeQuartic (f : Int) : residual (-3*f) f (12*f) = -26*f := by
  unfold residual
  omega

#print axioms compose
#print axioms ledger
#print axioms singlePass
#print axioms doublePass
#print axioms observable
#print axioms blind
#print axioms direction
#print axioms phaseGuard
#print axioms noOverlap
#print axioms commonTerm
#print axioms birefringent
#print axioms singleInvariant
#print axioms pureQuartic
#print axioms volumeQuartic
end Transfer
