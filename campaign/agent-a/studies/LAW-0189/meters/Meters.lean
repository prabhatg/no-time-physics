import Std
namespace Meter189
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- E_l,E_h moving, A_l,A_h at rest. The difference of squared
-- gaps is also the difference of energy-squared increments.
theorem beat (h l a b : Int) :
    (h-l)*(h+l)-(a-b)*(a+b)=(h*h-a*a)-(l*l-b*b) := by poly

theorem common (h l a b k : Int)
    (u : h*h-a*a=k) (v : l*l-b*b=k) :
    (h-l)*(h+l)=(a-b)*(a+b) := by
  have m:=beat h l a b
  omega

-- Derivative numerator after using c²−s²=1.
theorem slope (c s x : Int) (h : c*c-s*s=1) :
    s*s+(c+2)*c-(1+2*c)-2*x*s=2*s*(s-x) := by poly

-- Odd total label 1 with two half-shifted constituents.
theorem split (j k : Int) (a : j+k=1) : (2*j+1)+(2*k-1)=2 := by omega
theorem twist (e : Int) : e*e-e*e=0 := by omega

-- Two-dimensional steps commute, so the two orderings must co-terminate.
theorem square (x i j : Int) : x+i+j=x+j+i := by omega

-- Six oriented plaquettes. Four edge paths around opposite pairs of faces.
theorem cube (x xy xz xyz y yx yz yxz z zx zy zxy : Int) :
    (yx+zxy-yxz-zx)+(zy+xyz-zxy-xy)+(xz+yxz-xyz-yz)
    -((y+zy-yz-z)+(z+xz-zx-x)+(x+yx-xy-y))=0 := by poly

theorem noise (a b c d e f k : Int)
    (u : a ≤ k) (v : b ≤ k) (w : c ≤ k)
    (r : -k ≤ d) (s : -k ≤ e) (t : -k ≤ f) :
    a+b+c-d-e-f ≤ 6*k := by omega
end Meter189
