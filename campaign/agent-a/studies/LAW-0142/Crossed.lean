import Std
open Std.Internal
namespace Crossed
set_option maxHeartbeats 4000000
-- Loop counts for graphs of light lines joining hard vertices.
theorem noOpenHeavyTree (v e : Nat) (legs : 2*v≤2*e) : e+1≠v := by omega
theorem twoCuts (l r n total : Nat) (a : 1≤l) (b : 1≤r)
    (c : 2≤n) (h : total+1=l+r+n) : total≥3 := by omega
theorem oneBridge (l r n : Nat) (a : 1≤l) (b : 1≤r)
    (c : 1≤n) (h : 3=l+r+n) : n=1 ∧ l=1 ∧ r=1 := by omega
theorem degreeSix (l r t : Nat) (a : 4≤l) (b : 4≤r)
    (c : t+2=l+r) : t≥6 := by omega
theorem factorPole (a b q x y : Int) (ha : q*x=a+b) (hb : q*y=b) :
    q*(x-y)=a := by rw [Int.mul_sub];omega
theorem subtraction (a b q x y : Int) (ha : q*x=a+b) (hb : q*y=b)
    (c : q≠0) (v : Int) (hv : q*v=a) : x-y=v :=
  Int.eq_of_mul_eq_mul_left c ((factorPole a b q x y ha hb).trans hv.symm)
theorem noAtPole (x : Int) : 0*x=0 := by simp
theorem putBack (a b q : Int) : (a+q*b)-q*b=a := by omega
theorem poleWeight (w : Int) : -32-32+w*8=0 ↔ w=8 := by omega
theorem finiteWeight (w : Int) : 96+64-w*20=0 ↔ w=8 := by omega
theorem sectorSum (a b c x y z : Int) (l : a+2*x=96) (r : b+2*y=64)
    (s : c+2*z= -20) : a+b+8*c= -2*(x+y+8*z) := by omega
theorem conversion (p q m v : Int) (h : m=16*(p-q)+48*q)
    (j : v= -32*(p-q)-96*q) : v+2*m=0 := by omega
theorem positive (p q m : Int) (h : m=16*(p-q)+48*q)
    (a : p>0) (b : q≥0) : m>0 := by omega
theorem rank (n k : Int) : (n+1)*k=n*k+k := by simp [Int.add_mul]
theorem shift (d b : Int) (r : d+2*b=0) (a : b>0) : d<0 := by omega
theorem zeroCriterion (m g d : Int) (a : m=2*g) (b : m=d-4) :
    g=0 ↔ d=4 := by omega
theorem residue (u v w : Int) (a : v= -2*u) (b : w=8*v) :
    w= -16*u := by omega
theorem highPower (x y : Int) :
    (x+y)*(x+y)-(x-y)*(x-y)=4*(x*y) := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_comm]
  omega
#print axioms noOpenHeavyTree
#print axioms twoCuts
#print axioms oneBridge
#print axioms degreeSix
#print axioms factorPole
#print axioms subtraction
#print axioms noAtPole
#print axioms putBack
#print axioms poleWeight
#print axioms finiteWeight
#print axioms sectorSum
#print axioms conversion
#print axioms positive
#print axioms rank
#print axioms shift
#print axioms zeroCriterion
#print axioms residue
#print axioms highPower
end Crossed
