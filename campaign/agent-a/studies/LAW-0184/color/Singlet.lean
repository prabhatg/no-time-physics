import Std
namespace Singlet
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Slope simplification via z=(r+l²)/(l(1+r)).
theorem pole (r l : Int) :
  r*((1+r)-(r+l*l)) = (r+l*l)-l*l*(1+r) := by poly

theorem gap (l : Int) :
  1-3*l+l*l-l*(2-3*l) = (1-4*l)*(1-l) := by poly

theorem formDiff (x y l : Int) :
  l*(x-l)*(1-l*y)-l*(y-l)*(1-l*x) =
   l*(1-l*l)*(x-y) := by poly

-- 1-l*z = (1-l²)/(1+r).
theorem velocity (r l : Int) :
   (1+r)-(r+l*l) = (1+l)*(1-l) := by poly

theorem directedElimination (c l : Int) :
    l*c*(1-l*c)-l*l*(1-c*c) = l*(c-l) := by poly

theorem monotonicity (x y l : Int) :
  (x+l*l)*(1+y)-(y+l*l)*(1+x) = (x-y)*(1-l*l) := by poly

-- Gauge-invariant origin/sink norm under left/right rotations, conditional on
-- isometries that preserve the matrix norm.
theorem normInvariant {X : Type} (L R : X → X) (norm : X → Nat)
    (u : ∀ a, norm (L a) = norm a) (v : ∀ a, norm (R a) = norm a) (x : X) :
    norm (L (R x)) = norm x := (u _).trans (v _)

#print axioms pole
#print axioms gap
#print axioms formDiff
#print axioms velocity
#print axioms directedElimination
#print axioms monotonicity
#print axioms normInvariant
end Singlet
