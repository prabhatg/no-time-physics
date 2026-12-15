import Std
namespace Loops

-- Noncommutative cancellation of local changes of frame along a path.
variable {G A : Type} (op : G → G → G) (inv : G → G)
    (assoc : ∀ a b c : G, op (op a b) c = op a (op b c))
    (cancelPair : ∀ a b : G, op (inv a) (op a b) = b)
    (tr : G → A) (cyclic : ∀ a b : G, tr (op a b) = tr (op b a))
def frame (a u b : G) : G := op a (op u (inv b))
include assoc cancelPair in
theorem join (a u b v c : G) :
    op (frame op inv a u b) (frame op inv b v c) = frame op inv a (op u v) c := by
  unfold frame
  simp only [assoc,cancelPair]

include assoc cancelPair cyclic in
theorem loop (a u : G) : tr (frame op inv a u a) = tr u := by
  unfold frame
  rw [← assoc, cyclic, cancelPair]

theorem centreTelescopes (a b c d e f g m n : Int)
    (h : a+b-d-g=3*m) (k : g+c-e-f=3*n) :
    a+b+c-d-e-f=3*(m+n) := by omega

theorem centreStar (a b c m n : Int)
    (h : a-b=3*m) (k : a-c=3*n) : b-c=3*(n-m) := by omega

theorem localPotential (a b c d : Int)
    (h : a+b=c) (k : a+d=c) : b=d := by omega

-- Clearing powers of the common rational denominator in the tensor recurrence.
theorem tileInduction (a : Nat → Nat) (k : Nat) (base : a 0=1)
    (step : ∀ j, a (j+1)=a j*k) (n : Nat) : a n=k^n := by
  induction n with
  | zero => exact base
  | succ n ih => rw [step,ih,Nat.pow_succ]

theorem rectangle (m n : Nat) :
    2*m*n+m+n+1 = (m+1)*(n+1)+m*n := by
  simp only [Nat.add_mul,Nat.mul_add,Nat.mul_one,Nat.one_mul,Nat.mul_assoc]
  omega

theorem normDimension (a b : Int) :
    (a+1)*(b+1)*(a+b+2) + (a-1)*(b+2)*(a+b+1) + a*b*(a+b) =
    3*a*(b+1)*(a+b+1) := by
  -- p=a−1, q=b
  have h2 : (2:Int)=1+1 := rfl
  have h3 : (3:Int)=1+1+1 := rfl
  simp only [h2,h3,Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_one,Int.one_mul]
  simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega
end Loops
#print axioms Loops.join
#print axioms Loops.loop
#print axioms Loops.centreTelescopes
#print axioms Loops.centreStar
#print axioms Loops.localPotential
#print axioms Loops.tileInduction
#print axioms Loops.rectangle
#print axioms Loops.normDimension
