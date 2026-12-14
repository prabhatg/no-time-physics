import Std
namespace Index
set_option maxHeartbeats 4000000

-- Cleared integral pairings. No geometry postulated as a Lean axiom.
theorem noether (d e x : Int) (h : d+e=12) :
    d*x+e*x=12*x := by rw [← Int.add_mul,h]
theorem adjunction (x y w : Int) :
    x+y-(x+y+w+w) = -2*w := by omega
theorem descent (n c d : Int) (a : 3*n=9) (b : 3*c=36) (h : 3*d=36) :
    n=3 ∧ c=12 ∧ d=12 := by omega
theorem fixedRank (r t : Int) (a : 2+t=3) (b : 3*r=7+2*t) : r=3 := by omega
theorem quotient (x y z : Int) (a : x=3+3) (b : 2*(x-y)=z) (c : 3*z= -18) :
    y=9 ∧ y-x=3 := by omega
theorem splitIndex (f g t : Int) (p : f-g=t) (q : 2*t=0) : f=g := by omega
theorem source (v h w c : Int) (p : v+h+w=c) :
    (2*v-c)+(2*h-c)+2*w=0 := by omega
theorem charge (v h c : Int) (p : v=c) (q : h=0) :
    (2*v-c)=c ∧ (2*h-c)= -c := by omega
theorem visibility (v h w c : Int) (p : v+h+w=c) (a : h=0) (b : w=0) :
    v=c := by omega
theorem primitive (u v : Int) (a : u+v=0) : 12*u+12*v=0 := by omega
theorem tensor (a b c : Int) (p : 3*a=3*b) (q : 3*c=12*a) :
    c=4*a ∧ c=4*b := by omega
theorem squareSum (d e f k : Int)
    (p : d= -8*k) (q : e= -8*k) (r : f= -8*k) :
    -(d+e+f)=2*(12*k) := by omega
theorem pairings (x y : Int) :
    (x+y)*(x+y)-x*x-y*y=2*(x*y) := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_comm];omega
theorem chernEquality (a b c d : Int) (u : 2*a=b-c) (v : 2*d=b-c) : a=d := by omega
theorem monad (b c r n : Int) (u : b-c=3) (v : r=b-c) (w : 6*n=5*126) :
    r=3 ∧ n=105 := by omega
theorem noUniversal (f : Int → Int) (p : f 50=105) (q : f 50=90) : False := by omega
theorem blind (f : Int → Int) (p : f 12=3) (q : f 12=0) : False := by omega
theorem netDoesNotCountPairs (x y : Int) (h : x-y=3) : x+2-(y+2)=3 := by omega

-- Arbitrary del Pezzo degrees and covering order; no division.
theorem indexProduct (m n a b u v : Int) (nz : m ≠ 0)
    (idx : m*n = a*b) (left : m*u = 12*a) (right : m*v = 12*b) :
    144*n = m*(u*v) := by
  apply Int.eq_of_mul_eq_mul_left nz
  calc
    m*(144*n) = 144*(m*n) := Int.mul_left_comm _ _ _
    _ = (12*12)*(a*b) := by rw [idx]; rfl
    _ = (12*a)*(12*b) := by
      simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
    _ = (m*u)*(m*v) := by rw [left,right]
    _ = m*(m*(u*v)) := by
      simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
theorem slopeWall (i j k x y : Int) (a : i=0) (b : j=0) (c : k=0) :
    x*x*i+2*x*y*j+y*y*k=0 := by simp [a,b,c]
#print axioms indexProduct
#print axioms slopeWall
#print axioms noether
#print axioms adjunction
#print axioms descent
#print axioms fixedRank
#print axioms quotient
#print axioms splitIndex
#print axioms source
#print axioms charge
#print axioms visibility
#print axioms primitive
#print axioms tensor
#print axioms squareSum
#print axioms pairings
#print axioms chernEquality
#print axioms monad
#print axioms noUniversal
#print axioms blind
#print axioms netDoesNotCountPairs
end Index
