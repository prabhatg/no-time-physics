import Std
namespace Transverse
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- X² + Y² + h² - 1 = 2hXY after imposing the sine and cosine relations.
theorem halfAngle (x y h : Int) (H : (y-x*h)*(y-x*h)=(1-x*x)*(1-h*h)) :
    x*x+y*y+h*h-1 = 2*h*x*y := by
  have a : (y-x*h)*(y-x*h)-(1-x*x)*(1-h*h) =
      x*x+y*y+h*h-1-2*h*x*y := by poly
  omega

-- Exchange pole split with z+1 in the denominator.
theorem split (k z d : Int) :
    (k+z)*(d+1) = (k+d)*(z+1)+(k-1)*(d-z) := by poly

-- Matrix monotonicity reduced to scalar quadratic forms and positive denominators.
theorem decreasing (u v d l c r : Int) :
 ((l*(v-u))*((u+1)*(v+1)*(d-u)*(d-v))+
   c*((v+1)-(u+1))*(d-u)*(d-v)+r*((d-u)-(d-v))*(u+1)*(v+1)) =
 (v-u)*(l*((u+1)*(v+1)*(d-u)*(d-v))+c*(d-u)*(d-v)+r*(u+1)*(v+1)) := by
  rw [show (v+1)-(u+1)=v-u by omega, show (d-u)-(d-v)=v-u by omega]
  simp only [Int.mul_add,Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]

theorem cauchyStep (a b x y : Int) :
    (a*a+b*b)*(x*x+y*y)-(a*x+b*y)*(a*x+b*y)=(a*y-b*x)*(a*y-b*x) := by poly

theorem slopeMargin (w p c : Int) (hw : 0 < w)
    (hp : p ≤ 2*c*w) : 0 < (1+2*c)*w-p ∧ w ≤ (1+2*c)*w-p := by
   rw [Int.add_mul,Int.one_mul]
   omega

theorem screeningCap (z target k n b : Int) (h : z = k+b)
  (h0 : 0 ≤ n) (h1 : 0 ≤ b) (h2 : n*z=target) : n*k ≤ target := by
   have hm := Int.mul_nonneg h0 h1
   rw [h,Int.mul_add] at h2
   omega

-- Imaginary part after multiplying out the two positive squared moduli.
theorem imaginary (x y l c r : Int) (hx : 0 < x) (hy : 0 < y)
    (hl : 0 ≤ l) (hc : 0 ≤ c) (hr : 0 ≤ r) (h : 0 < l+c) :
    0 < l*x*y+c*y+r*x := by
  have hrx := Int.mul_nonneg hr (Int.le_of_lt hx)
  have hcy := Int.mul_nonneg hc (Int.le_of_lt hy)
  by_cases e : l = 0
  · have hcy' := Int.mul_pos (show 0 < c by omega) hy
    rw [e, Int.zero_mul, Int.zero_mul]
    omega
  · have hxy := Int.mul_pos (Int.mul_pos (show 0 < l by omega) hx) hy
    omega

-- Contract the two putative null equations against their own blocks.
-- Positive UU and negative TT cannot give a nonzero null vector.
theorem opposite (uu tt mixed : Int)
    (hp : 0 ≤ uu) (hn : tt ≤ 0)
    (a : uu+mixed=0) (b : tt+mixed=0) :
    uu=0 ∧ tt=0 := by omega

theorem third (w p c : Int) (hw : 0 < w) (hc : c ≤ 1)
    (hp : p ≤ 2*c*w) : (1+2*c)*w ≤ 3*((1+2*c)*w-p) := by
   have h := Int.mul_le_mul_of_nonneg_right hc (Int.le_of_lt hw)
   rw [Int.one_mul] at h
   rw [Int.mul_assoc] at hp
   rw [Int.add_mul,Int.one_mul,Int.mul_assoc]
   omega
end Transverse
