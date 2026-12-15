import Std
namespace Port
set_option maxHeartbeats 3000000
macro "poly176" : tactic => `(tactic|
  (simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_one, Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
   all_goals omega))
-- Phases measured in a common integer unit. Reduce modulo any common period afterwards.
def shifted (U : Nat → Nat → Int) (g : Nat → Int) (x y : Nat) := U x y + g y - g x
def line (U : Nat → Nat → Int) (x : Nat) : List Nat → Int
| [] => 0
| y::r => U x y + line U y r
def tip (x : Nat) : List Nat → Nat
| [] => x
| y::r => tip y r
theorem covariant (U : Nat → Nat → Int) (g : Nat → Int) (x : Nat) (l : List Nat) :
    line (shifted U g) x l = line U x l + g (tip x l) - g x := by
  induction l generalizing x with
  | nil => simp [line,tip]
  | cons y r ih =>
    simp only [line,tip,shifted]
    rw [ih y]
    omega
theorem loop (U : Nat → Nat → Int) (g : Nat → Int) (x : Nat) (l r : List Nat)
    (h : tip x l = tip x r) :
    line (shifted U g) x l - line (shifted U g) x r = line U x l - line U x r := by
  rw [covariant,covariant,h]
  omega
theorem gauss (n q : Int) : (n+q)+(-n)=q ∧ -n+(n+q)=q := by omega
theorem work (n q : Int) :
    (n+q)^2 + n^2 - (n^2+n^2) = q^2+n*q+n*q := by poly176
theorem pair (a b q : Int) (h : a+q=b) : -a= -b+q := by omega
theorem mismatch (n q : Int) :
    (q^2+n*q+n*q) - (q^2-(n+q)*q-(n+q)*q) =
    ((n+q)^2+(n+q)^2)-(n^2+n^2) := by poly176
theorem sameEnergy (n q : Int) (h : n+n+q=0) : (n+q)^2=n^2 := by
  have t : n+q= -n := by omega
  rw [t]
  poly176
theorem kick (n q k : Int) : k*(n+q)-k*n=k*q := by poly176
theorem budget (n q w E : Int) (a : E=w+n^2+n^2) :
    E-(n+q)^2-(n+q)^2=w-(q^2+q^2+n*q+n*q+n*q+n*q) := by subst E; poly176
theorem record (a b c : Int) :
    (a+b)^2+(a-b)^2+c*c+c*c = a*a+a*a+b*b+b*b+c*c+c*c := by poly176
theorem contrast (x y : Int) : (x+y)^2-(x-y)^2=x*y+x*y+x*y+x*y := by poly176
theorem radial (a b : Int) :
    (1-(a+b)^2)*(1-(a-b)^2)=1-(a*a+a*a+b*b+b*b)+(a*a-b*b)^2 := by poly176
theorem tangent (x : Int) :
    (1-x)^2*(1+x+x) = (1-x*x)+(1-x*x)+(1-x*x)-(1-x*x*x)-(1-x*x*x) := by poly176
theorem magnetic (b x y : Int) :
    (b*x)^2+((-b)*y)^2=b^2*(x^2+y^2) := by poly176
#print axioms covariant
#print axioms loop
#print axioms gauss
#print axioms work
#print axioms pair
#print axioms mismatch
#print axioms sameEnergy
#print axioms kick
#print axioms budget
#print axioms record
#print axioms contrast
#print axioms radial
#print axioms tangent
#print axioms magnetic
end Port
