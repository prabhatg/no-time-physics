import Std
open Std.Internal
namespace Matching
set_option maxHeartbeats 4000000
-- All homogeneous quantities can be multiplied by the same positive denominator.
theorem reduction (p q a s b d : Int) (ha : a=8*p+6*q)
    (hs : s= -16*(p+q)+d) (hr : s+2*b=0) : 2*(a-b)=d-4*q := by omega
theorem strict (p q a s b d : Int) (ha : a=8*p+6*q)
    (hs : s= -16*(p+q)+d) (hr : s+2*b=0) : a<b ↔ d<4*q := by omega
theorem irregular (s b c : Int) (h : s+2*b+c=0) : s+2*b≠0 ↔ c≠0 := by omega
theorem localGap (p q : Int) : (8*p+6*q)-8*p=6*q := by omega
theorem jordan (p q : Int) : 6*p-(8*q+6*p)= -8*q := by omega
theorem pole (x y z w : Int) (h : x=16) (k : y=16) (l : z= -4)
    (cancel : x+y+w*z=0) : w=8 := by subst z;omega
theorem originZero : (-24:Int)-24+8*6=0 := by decide
theorem spinWeight (p : Int) (h : p=1 ∨ p= -1) :
    (1+p)*(1+p)=2*(1+p) := by rcases h with h|h <;> subst p <;> decide
theorem parentSplit (x y : Int) : (x+y)+(x-y)=2*x := by omega
theorem kinetic (l unit v w : Int) (h : v= -32*(unit-l)) (j : w= -96*l) :
    v+w= -32*(unit+2*l) := by omega
theorem widens (l unit v w : Int) (h : v= -32*(unit-l)) (j : w= -96*l)
    (u : 0<unit) (hl : 0≤l) : v+w<0 := by omega
theorem ranks (k p d₄ d₆ : Int) (h : d₄=2*k) (j : d₆=3*(k+p)) :
    2*d₆-3*d₄=6*p := by omega
theorem extraction (k p d₄ d₆ : Int) (h : d₄=2*k) (j : d₆=3*(k+p))
    (equal : 2*d₆=3*d₄) : p=0 := by omega
-- Add local packets. r1,r2,r3 denote residues before the flavor multiplicity.
def net (a : Int × Int × Int) := a.1+a.2.1+8*a.2.2
theorem allPackets (l : List (Int × Int × Int)) (h : ∀ a ∈ l, net a=0) :
    (l.map net).sum=0 := by
  induction l with
  | nil => decide
  | cons a l ih =>
    have aa := h a (by simp)
    have bb := ih (fun v hv => h v (by simp [hv]))
    simp [aa,bb]
theorem recoilScale (p v : Int) : (p+1)*v=p*v+v := by simp [Int.add_mul]
theorem packetRank (p k l : Int) :
    (p+1)*(k+(p-1)*l)=p*k+k+(p*p-1)*l := by
  simp only [Int.mul_add,Int.add_mul,Int.sub_mul,Int.mul_sub,Int.one_mul,Int.mul_one,Int.mul_assoc]
  omega
theorem masterUnique (r x y a : Int) (h : r*x=a) (j : r*y=a) (nz : r≠0) :
    x=y := Int.eq_of_mul_eq_mul_left nz (h.trans j.symm)
theorem nonresonant (n m : Int) : 2*n-2*m+3≠0 := by omega
theorem rises (n h l : Int) (hn : 1≤n) (hh : 2*l≤h) (hq : 0<h) :
    2*(n*l)<(n+1)*h := by
  have he := Int.mul_le_mul_of_nonneg_left hh (show 0≤n by omega)
  rw [Int.mul_left_comm] at he
  rw [Int.add_mul, Int.one_mul]
  omega
#print axioms reduction
#print axioms strict
#print axioms irregular
#print axioms localGap
#print axioms jordan
#print axioms pole
#print axioms originZero
#print axioms spinWeight
#print axioms parentSplit
#print axioms kinetic
#print axioms widens
#print axioms ranks
#print axioms extraction
#print axioms allPackets
#print axioms recoilScale
#print axioms packetRank
#print axioms masterUnique
#print axioms nonresonant
#print axioms rises
end Matching
