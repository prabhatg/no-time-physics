import Lean

namespace T25
abbrev R := Std.Internal.Rat
-- Pair (a,b) represents a+b√2. The weighted check needs rational linear operations only.
structure RootPair where
  a : R
  b : R
  deriving DecidableEq

def scale (w : R) (x : RootPair) : RootPair := ⟨w*x.a,w*x.b⟩
def plus (x y : RootPair) : RootPair := ⟨x.a+y.a,x.b+y.b⟩
def tauR : RootPair := ⟨-((20:R)/9),1⟩
def tauT : RootPair := ⟨-((2:R)/9),(1:R)/2⟩
def dwell : RootPair := ⟨-((4:R)/9),(5:R)/9⟩
theorem weak_sum : plus (scale ((1:R)/9) tauR) (scale ((8:R)/9) tauT) = dwell := by decide
#print axioms weak_sum
end T25
