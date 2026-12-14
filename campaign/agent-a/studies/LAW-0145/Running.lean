import Std
namespace Running
set_option maxHeartbeats 4000000

structure Spectrum where
  l : Int
  q : Int
  h : Int
def color (p : Spectrum) := 3*(p.q+p.h)
def left (p : Spectrum) := 3*(p.q+p.l)
def right (p : Spectrum) := 3*(p.h+p.l)
theorem reconstruct (p : Spectrum) :
    left p+right p-color p=6*p.l ∧ left p+color p-right p=6*p.q ∧
    right p+color p-left p=6*p.h := by
  unfold left right color; omega
theorem injective (p r : Spectrum) (a : left p=left r) (b : right p=right r)
    (c : color p=color r) : p=r := by
  have u : p.l=r.l ∧ p.q=r.q ∧ p.h=r.h := by
    unfold left right color at *;omega
  cases p; cases r; dsimp at u; congr 1 <;> omega
theorem equal (p : Spectrum) :
    (left p=right p ∧ right p=color p) ↔ (p.l=p.q ∧ p.q=p.h) := by
  unfold left right color;omega
theorem relative (p r : Spectrum)
    (a : left p-color p=left r-color r) (b : right p-color p=right r-color r) :
    p.l-r.l=p.q-r.q ∧ p.q-r.q=p.h-r.h := by
  unfold left right color at *;omega
theorem shift (p : Spectrum) (n : Int) :
    color ⟨p.l+n,p.q+n,p.h+n⟩=color p+6*n := by
  change 3*(p.q+n+(p.h+n))=3*(p.q+p.h)+6*n
  omega
theorem anomaly (f a g b : Int) (u : f-a=3) (v : g-b=3) :
    3*(f-a)-3*(g-b)=0 := by omega
theorem pairs (u v : Int) :
    -18+3*(6+2*u+2*v)=2*(3*(u+v)) := by omega
theorem blind (p : Spectrum) (a : p.l=4) (b : p.q=4) (c : p.h=4) :
    left p=24 ∧ right p=24 ∧ color p=24 := by
  unfold left right color;omega
theorem silent (p : Spectrum) (a : left p=0) (b : right p=0) (c : color p=0) :
    p.l=0 ∧ p.q=0 ∧ p.h=0 := by unfold left right color at *;omega
theorem lower (l : Int) (u : l≤2) :
    30-3*l≥24 ∧ 2*(30-3*l)-24≥24 := by omega
theorem distinguishing (l : Int) :
    (30-3*l=24) ↔ (l=2) := by omega
theorem positiveWindow (x t : Int) (h : 2*x-24*t>0) : 12*t<x := by omega

#print axioms reconstruct
#print axioms injective
#print axioms equal
#print axioms relative
#print axioms shift
#print axioms anomaly
#print axioms pairs
#print axioms blind
#print axioms silent
#print axioms lower
#print axioms distinguishing
#print axioms positiveWindow
end Running
