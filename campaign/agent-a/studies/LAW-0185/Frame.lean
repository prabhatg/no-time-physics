import Std
namespace Frame
set_option maxHeartbeats 6000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

theorem boost (t x b : Int) (hx : 0 ≤ x) (ht : 0 < t) :
    32*t < (25*t+30*b+9*x)+(25*t-30*b+9*x) := by omega

theorem nulls (t x b : Int) (ht : 0 ≤ t) (hx : 0 ≤ x)
    (l : t + x - 2*b = 0) (r : t + x + 2*b = 0) :
    t = 0 ∧ x = 0 ∧ b = 0 := by omega

theorem noSymmetricResponse {X : Type} (K : X → X → Int) (R : X → X → Prop)
    (sym : ∀ x y, K x y = K y x) (asym : ∀ x y, R x y → ¬ R y x)
    (causal : ∀ x y, K x y ≠ 0 → x = y ∨ R x y)
    (u v : X) (ne : u ≠ v) : K u v = 0 := by
  apply Classical.byContradiction
  intro h
  have h' : K v u ≠ 0 := by rw [sym v u]; exact h
  exact asym u v ((causal u v h).resolve_left ne) ((causal v u h').resolve_left (Ne.symm ne))

theorem curl (a b c d u v w z h : Int) :
    (a+u-v+h)+(b+v-z+h)-(c+u-w+h)-(d+w-z+h)=a+b-c-d := by omega

theorem twoLengths (u v w a b h : Int)
    (e : u-v=h) (f : v-w=h) (g : u-a=h) (i : a-b=h) (j : b-w=h) : h=0 := by omega

theorem variance (a b x y : Int) :
    (a+b)*(a*x*x+b*y*y)-(a*x+b*y)*(a*x+b*y)=a*b*(x-y)*(x-y) := by poly

theorem transverseBound (p q a b : Int) :
    (p*p+q*q)*(a*a+b*b)-(p*b-q*a)*(p*b-q*a)=(p*a+q*b)*(p*a+q*b) := by poly

-- 48 times the lower bound on each diagonal. The certified interpolation is
-- (4-x) times the x=0 face plus x times the x=4 face, divided by 4.
def margin (x y z : Int) := 48-4*(y+z)+y*z-(x+y)*(4-z)-(x+z)*(4-y)
theorem interpolate (x y z : Int) :
    4*margin x y z=(4-x)*margin 0 y z+x*margin 4 y z := by unfold margin; poly
theorem face4 (y z : Int) : margin 4 y z=(4-y)*(4-z) + 2*(y*z) := by unfold margin;poly
theorem face0 (y z : Int) : margin 0 y z=3*((4-y)*(4-z))+4*(y+z) := by unfold margin;poly
theorem lower (x y z : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (ux : 0 ≤ 4-x) (uy : 0 ≤ 4-y) (uz : 0 ≤ 4-z) : 0 ≤ margin x y z := by
  have m := Int.mul_nonneg uy uz
  have n := Int.mul_nonneg hy hz
  have a : 0 ≤ margin 0 y z := by rw [face0]; omega
  have b : 0 ≤ margin 4 y z := by rw [face4]; omega
  have := Int.mul_nonneg ux a
  have h := Int.mul_nonneg hx b
  have k := interpolate x y z
  omega

theorem cubicCorrection (x y z w : Int) :
    x*x+y*y+z*z+w*w+2*(x*y+x*z+x*w+y*z+y*w+z*w)=(x+y+z+w)*(x+y+z+w) := by poly
end Frame

namespace Frame
-- Choose B=144 b. Matching both polarizations at spatial (x,x,0)
-- implies B=1. The all-pi spatial corner needs 2B >= 3.
theorem splitIdentity (x B : Int) :
    (12-x)*(4-x)-(48-16*x+B*x*x)=(1-B)*x*x := by poly
theorem corner (B : Int) (polar : (12-1)*(4-1)=(48-16+B)) : 2*B < 3 := by omega
end Frame
