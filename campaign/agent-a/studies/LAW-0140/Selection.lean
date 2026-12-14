import Std
open Std.Internal
namespace Selection
-- Counts may represent any rational table by clearing denominators.
-- a,b = R,D at origin. c,d = R,D at offset. x,y = RD,DR.
def floorGap (a b c d n : Int) := max (-(min b c)) (a+d-n)
theorem unavoidable (a b c d n x y : Int)
    (hx : 0≤x) (h1 : y≤b) (h2 : y≤c) (h3 : a+d+y≤n+x) :
    floorGap a b c d n≤x-y := by unfold floorGap;omega
theorem threeByThree (rr rd ru dr dd du ur ud uu : Int)
    (h1 : rd≥0) (h2 : dd≥0) (h3 : du≥0)
    (h4 : rr≥0) (h5 : ur≥0) (h6 : uu≥0) :
    floorGap (rr+rd+ru) (dr+dd+du) (rr+dr+ur) (rd+dd+ud)
      (rr+rd+ru+dr+dd+du+ur+ud+uu) ≤ rd-dr := by
  apply unavoidable <;> omega
theorem sharp (a b c d n : Int) (ha : a≥0) (hb : b≥0) (hc : c≥0)
    (hd : d≥0) (h : a+b≤n) (k : c+d≤n) :
    ∃ rr rd ru dr dd du ur ud uu : Int,
      rr≥0 ∧ rd≥0 ∧ ru≥0 ∧ dr≥0 ∧ dd≥0 ∧ du≥0 ∧ ur≥0 ∧ ud≥0 ∧ uu≥0 ∧
      rr+rd+ru=a ∧ dr+dd+du=b ∧ ur+ud+uu=n-a-b ∧
      rr+dr+ur=c ∧ rd+dd+ud=d ∧ ru+du+uu=n-c-d ∧ rd-dr=floorGap a b c d n := by
  let y := min b c
  let x := max 0 (a+d+y-n)
  let z := min a (c-y)
  let w := min (b-y) (d-x)
  refine ⟨z,x,a-z-x,y,w,b-y-w,c-z-y,d-x-w,n-a-b-(c-z-y)-(d-x-w),?_⟩
  unfold floorGap
  dsimp [w,z,x,y]
  omega
theorem strict (a b c d n : Int) (hb : b≥0) (hc : c≥0) :
    floorGap a b c d n>0 ↔ a+d>n := by unfold floorGap;omega
theorem reversal (a b c d n : Int) (hb : b>0) (hc : c>0) :
    floorGap a b c d n<0 ↔ a+d<n := by unfold floorGap;omega
theorem complete (rr rd dr dd : Int) :
    rd-dr=(rr+rd)-(rr+dr) ∧ rd-dr=(rr+rd)+(rd+dd)-(rr+rd+dr+dd) := by omega
theorem budget (rr rd ru dr dd du ur ud uu : Int) :
    rd+dr+(rr+dd)+(ru+du+ur+ud+uu)=rr+rd+ru+dr+dd+du+ur+ud+uu := by omega
theorem threshold (h n : Int) (hh : h≥0) :
    floorGap (320*h) (245*h) (113*h) (452*h) (565*n)>0 ↔
    772*h>565*n := by unfold floorGap;constructor <;> intro h1 <;> omega
theorem selectionWitness : floorGap 320 245 113 452 1130= -113 := by decide
theorem equalCoverage : floorGap 320 245 113 452 565=207 := by decide
theorem lowerWhenFull (x y : Int) (h : x-y=207) (j : y≤113) :
    433*x≥320*(x+y) := by omega
theorem separate (x y : Int) (h : 49*x=256*y) :
    305*x=256*(x+y) := by omega
theorem noTag (x y : Int) (h : x≥0) (k : y≥0) (z : x+y=0) :
    x=0 ∧ y=0 := by omega
theorem conditional (x y : Int) : x>y ↔ 2*x>x+y := by omega
theorem binaryWeights : (16:Rat)*16/(14*14+16*16)=64/113 ∧
    (12:Rat)*12/(14*14+12*12)=36/85 ∧ (4:Rat)*4/(8*8+4*4)=1/5 := by decide
theorem matchedOdds : ((64:Rat)/113*(4/5))/((49:Rat)/113*(1/5))=256/49 := by decide

#print axioms unavoidable
#print axioms threeByThree
#print axioms sharp
#print axioms strict
#print axioms reversal
#print axioms complete
#print axioms budget
#print axioms threshold
#print axioms selectionWitness
#print axioms equalCoverage
#print axioms lowerWhenFull
#print axioms separate
#print axioms noTag
#print axioms conditional
#print axioms binaryWeights
#print axioms matchedOdds
end Selection
