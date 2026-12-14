import Std
open Std.Internal
namespace Gravity
set_option maxHeartbeats 4000000
-- Denominators cleared in identities. Tides (x,y,-x-y).
theorem tide (x y : Int) :
    3*((x+y)*(x+y))+(x-y)*(x-y) =
    2*(x*x+y*y+(x+y)*(x+y)) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,Int.mul_comm]
  omega
theorem spread (x y z : Int) :
    (x-y)*(x-y)+(y-z)*(y-z)+(z-x)*(z-x)=
    3*(x*x+y*y+z*z)-(x+y+z)*(x+y+z) := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_comm]
  omega
theorem block (a b : Int) : a*b+b*(-a)=0 := by
  simp only [Int.mul_neg,Int.mul_comm];omega
theorem traceFix (a b t : Int) (h : a*t+b*t=0) (n : t≠0) :
    a= -b := by
  rw [← Int.add_mul] at h
  have k := (Int.mul_eq_zero.mp h).resolve_right n
  omega
theorem squareFix (c a d : Int) (h : (12*c*c-a*a)*d=0) (n : d≠0) :
    12*c*c=a*a := by
  have k := (Int.mul_eq_zero.mp h).resolve_right n
  omega
theorem twoValues (s t : Int) (q : s*s=t*t) : s=t ∨ s= -t := by
  have a : (s-t)*(s+t)=0 := by
    simp only [Int.sub_mul, Int.mul_add, Int.add_mul,Int.mul_sub,Int.mul_comm] at q ⊢
    omega
  rcases Int.mul_eq_zero.mp a with b|b <;> omega
theorem multiplicity (p q : Nat) (a : p+q=8) (b : p=q) : p=4 ∧ q=4 := by omega
theorem scalarCounts (p q : Nat) (a : p+q=9) : p≠q := by omega
theorem opposite (a b : Int) (h : a= -b) (n : b≠0) : a≠b := by omega
theorem unpolarized (p q t : Int) (a : 6*p=3*t) (b : 10*q=3*t) :
    2*p=t ∧ 3*p=5*q := by omega
theorem leakage (x t : Int) (h : 2*x=t) (p : 0≤t) (u : t≤10000) :
    0≤x ∧ x≤5000 := by omega
theorem spinorWeights (x y : Int) (hx : x=1 ∨ x= -1) (hy : y=1 ∨ y= -1) :
    x+2*y=3 ∨ x+2*y=1 ∨ x+2*y= -1 ∨ x+2*y= -3 := by omega
-- Twice the multiplicity-space spin is j, Clebsch-Gordan range begins at |j-3|.
theorem scalarForcesThree (j : Nat) (a : j≤3) (b : 3≤j) : j=3 ∧ j+3=6 := by omega
theorem maxSpinTwo (j : Nat) (l : 1≤j) (u : j+3≤4) :
    j=1 ∧ 3-j=2 ∧ j+3=4 := by omega
theorem balanced (n m : Nat) (h : 3*n+5*n=m) : 8*n=m := by omega
theorem scalarControl (a b : Int) : (a-b)*(a-b)-(a+b)*(a+b)= -4*(a*b) := by
  simp only [Int.mul_sub,Int.sub_mul,Int.add_mul,Int.mul_add,Int.mul_comm]
  omega
theorem centralSquare (x y : Int) (hx : x=0) (hy : 0<y) : x≠y := by omega
theorem twoPeaks (r s w : Int) (h : s<r) (hw : 0≤w)
    (test : w*s≥w*r) : w=0 := by
  by_cases hz : w=0
  · exact hz
  · have := Int.mul_pos (show 0<w by omega) (show 0<r-s by omega)
    rw [Int.mul_sub] at this
    omega
theorem equalSquare (r s w a : Int) (h : s<r) (hw : 0≤w)
    (test : a=w*s) (all : a≥w*r) : a=0 := by
  have hw0 := twoPeaks r s w h hw (by omega)
  rw [hw0,Int.zero_mul] at test
  exact test
theorem scalarPair (u v : Int) (p : -u<v) (q : v<u) :
    u-v>0 ∧ -u-v<0 := by omega
theorem axialRival : 6*(-2:Int)+3*4=0 ∧ 6*4+3*16=72 ∧ 6*(-8:Int)+3*64=144 := by decide
#print axioms tide
#print axioms spread
#print axioms block
#print axioms traceFix
#print axioms squareFix
#print axioms twoValues
#print axioms multiplicity
#print axioms scalarCounts
#print axioms opposite
#print axioms unpolarized
#print axioms leakage
#print axioms spinorWeights
#print axioms scalarForcesThree
#print axioms maxSpinTwo
#print axioms balanced
#print axioms scalarControl
#print axioms centralSquare
#print axioms twoPeaks
#print axioms equalSquare
#print axioms scalarPair
#print axioms axialRival
end Gravity
