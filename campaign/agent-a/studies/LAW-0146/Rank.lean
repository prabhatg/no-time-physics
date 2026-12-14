import Std
namespace Tangent
theorem middle (n incoming outgoing h : Nat)
    (dim : n = incoming + outgoing + h) :
    h = n - incoming - outgoing := by omega
theorem acyclic (n a b h : Nat) (d : n = a+b+h)
    (sat : n ≤ a+b) : h = 0 := by omega
theorem audit (n a b h : Nat) (d : n = a+b+h)
    (c : n = 458) (i : a = 90) (o : b = 352) : h=16 ∧ h≠20 := by omega
theorem phase (a b h : Nat) (d : 60 = a+b+h)
    (i : a = 12) (o : b = 48 ∨ b = 46) : h=0 ∨ h=2 := by omega
theorem jump (b h : Nat) (d : 458 = 90+b+h)
    (o : b = 344 ∨ b = 342) : h=24 ∨ h=26 := by omega
theorem quotient (i j : Nat) (n : i+2*j=74) (h : j=24 ∨ j=25) :
    i=26 ∨ i=24 := by omega
theorem pairedIndex (n m k : Nat) (a : n=m+3) (b : k≤m) :
    n-k=(m-k)+3 := by omega
theorem fixedRank (l q r : Nat) (a : l ≤ 2) (b : q=0) (c : r=0) :
    6-l+(4-q)+(4-r)≥12 := by omega
theorem specialRank (l q r : Nat) (a : l ≤ 5) (b : q≤2) (c : r≤2) :
    6-l+(4-q)+(4-r)≥5 ∧ l<6 := by omega
theorem absolute (l q r c x y : Int) (a : c=3*(q+r)) (b : x=3*(l+q))
    (d : y=3*(l+r)) : 6*l=x+y-c ∧ 6*q=c+x-y ∧ 6*r=c+y-x := by omega
theorem sharedShift (l q r t : Int) :
    3*((l+t)+(q+t))-3*((q+t)+(r+t))=3*(l+q)-3*(q+r) := by omega
theorem hidden (l q r a b c : Int)
    (x : 3*(l+q)-3*(q+r)=3*(a+b)-3*(b+c))
    (y : 3*(l+r)-3*(q+r)=3*(a+c)-3*(b+c)) :
    a-l=b-q ∧ b-q=c-r := by omega
theorem shiftNecessary (a b : Int) (fixed : 458=90+a+20) (obs : b=352) :
    b-a=4 := by omega
theorem noColor (x y z : Int) (v : (x+y)%3=0) (w : (x+z)%3=0) :
    (y-z)%3=0 := by omega
#print axioms middle
#print axioms acyclic
#print axioms audit
#print axioms phase
#print axioms jump
#print axioms quotient
#print axioms pairedIndex
#print axioms fixedRank
#print axioms specialRank
#print axioms absolute
#print axioms sharedShift
#print axioms hidden
#print axioms shiftNecessary
#print axioms noColor
end Tangent
