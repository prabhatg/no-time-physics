import Std
namespace Counts
abbrev Reading := Int × Int
def P0 : List Reading := [(20541, 20875), (20541, 21076), (20541, 21258), (20719, 21076), (20719, 21258), (20719, 21411), (20900, 21258), (20900, 21411), (21077, 21411), (21240, 20670)]
def N0 : List Reading := [(20541, 21411), (20719, 20670), (20900, 20670), (20900, 20875), (21077, 20670), (21077, 20875), (21077, 21076), (21240, 20875), (21240, 21076), (21240, 21258)]
def P1 : List Reading := [(20670, 20719), (20670, 20900), (20670, 21077), (20875, 20900), (20875, 21077), (20875, 21240), (21076, 21077), (21076, 21240), (21258, 21240), (21411, 20541)]
def N1 : List Reading := [(20670, 21240), (20875, 20541), (21076, 20541), (21076, 20719), (21258, 20541), (21258, 20719), (21258, 20900), (21411, 20719), (21411, 20900), (21411, 21077)]

def safe (p q : Reading) : Bool :=
  decide (p.1 - q.1 ≥ 153 ∨ q.1 - p.1 ≥ 153 ∨ p.2 - q.2 ≥ 153 ∨ q.2 - p.2 ≥ 153)
def apart (ps ns : List Reading) := ps.all (fun p => ns.all (safe p))
set_option maxRecDepth 8192
set_option maxHeartbeats 8000000
theorem allLeftFirst : apart P1 N1 = true := by decide
theorem allRightFirst : apart P0 N0 = true := by decide
theorem sharp : (20541,21258) ∈ P0 ∧ (20541,21411) ∈ N0 := by decide
def code (x : Int) : Nat :=
  (if x>20541 then 1 else 0) + (if x>20719 then 1 else 0) +
  (if x>21077 then 1 else 0) + (if x>21258 then 1 else 0)
def separate (p q : Reading) := code p.1 != code q.1 || code p.2 != code q.2
def valid (ps ns : List Reading) := ps.all (fun p => ns.all (separate p))
theorem fourRight : valid P0 N0 = true := by decide
theorem fourLeft : valid P1 N1 = true := by decide
#print axioms allLeftFirst
#print axioms allRightFirst
#print axioms sharp
#print axioms fourRight
#print axioms fourLeft
end Counts
