import Std
namespace Mobile
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
-- Abstract distance in a space with a uniformly bounded step.
theorem telescope {α : Type} (step : α → α) (d : α → α → Nat)
    (z : ∀ a, d a a = 0) (tri : ∀ a b c, d a c ≤ d a b + d b c)
    (D : Nat) (h : ∀ a, d a (step a) ≤ D)
    (path : Nat → α) (succ : ∀ i, path (i+1) = step (path i)) (m : Nat) :
    d (path 0) (path m) ≤ m*D := by
  induction m with
  | zero => simp [z]
  | succ n ih =>
    apply Nat.le_trans (tri (path 0) (path n) _)
    rw [succ, Nat.succ_mul]
    exact Nat.add_le_add ih (h _)

theorem square_step (a b m : Nat) (h : a ≤ m*b) :
    a*a ≤ m*m*(b*b) := by
  calc
    a*a ≤ (m*b)*(m*b) := Nat.mul_le_mul h h
    _ = _ := by simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

-- Lattice counts in sixteenths.
theorem cross (m : Int) : 24*m - 2*4 + m*2 = 2*(13*m-4) := by omega
theorem perimeter (m : Int) :
    24*(2*m+2) - 2*4*4 + 2*m*2 = 4*(13*m+4) := by omega
theorem growth (m : Int) :
    (13*m-4)*(13*m-4) - (13*m-12)*(13*m+4) = 64 := by poly
theorem gram (u v x y : Int) :
    (u*u+v*v)*(x*x+y*y)-(u*x+v*y)*(u*x+v*y) =
    (u*y-v*x)*(u*y-v*x) := by poly
theorem momentum (x y : Int) :
    2*(x*x+y*y)-(x+y)*(x+y)=(x-y)*(x-y) := by poly

-- Once overlap through 64 steps is < 2/3, applied at common denominator d.
theorem strict (d a b : Int) (h : 3*b < 2*d) (t : d-b ≤ 4096*(d-a)) :
    12288*a < 12287*d := by omega
theorem opposite (d a b : Int) (h : 3*b < 2*d) (t : d-b ≤ 4096*(d-a))
    (s : Int) (r : 2*s ≤ a) : 24576*s < 12287*d := by omega
theorem gap_constant : (22:Nat)*836*9 < 4*42849 := by decide

-- X^2−(16−2u)X+16u evaluated at X=u+v.
theorem axial (u v : Int) :
    (u+v)*(u+v)-(16-2*u)*(u+v)+16*u =
    3*u*u-(16-4*u-v)*v := by poly
theorem recoil (u v : Int) :
    u+v-u*(1-u)=v+u*u := by poly
theorem threshold (a b c : Int) :
    4*(a*a+b*b+c*c)-(a+b+c)*(a+b+c) =
    (a-b)*(a-b)+(b-c)*(b-c)+(c-a)*(c-a)+a*a+b*b+c*c := by poly
theorem ring (w : Int) :
    (-2-w)*(-2-w)*(-2-w)-4*(-2-w) = -(w*(w+2)*(w+4)) := by poly
theorem detector (x y : Int) :
    (x+y)*(x+y)-(x-y)*(x-y)=4*x*y := by poly
theorem paths (s d v : Int) (h : d = (2*s - 2*v)) :
    2*s-d = 2*v := by omega
theorem minmax (a b r : Int) (h : a ≤ b+r) (g : b ≤ a+r) :
    -r ≤ a-b ∧ a-b ≤ r := by omega
#print axioms telescope
#print axioms square_step
#print axioms cross
#print axioms perimeter
#print axioms growth
#print axioms gram
#print axioms momentum
#print axioms strict
#print axioms opposite
#print axioms gap_constant
#print axioms axial
#print axioms recoil
#print axioms threshold
#print axioms ring
#print axioms detector
#print axioms paths
#print axioms minmax
end Mobile
