import Std
namespace Layers
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- u/v is retention. Clear denominators v,v² of the first two averaged rows.
theorem one (u v : Int) : (v-u)-9*u = v-10*u := by omega

theorem two (u v : Int) :
    (v-u)*(v-u)-18*u*(v-u)+16*u*u = v*v-20*u*v+35*u*u := by poly

-- x0, x1, x2 are values of ANY analytic filter on the three motifs.
theorem dependency (u v c k x0 x1 x2 : Int)
    (p : x0 = c)
    (q : v*x1 = (v-10*u)*c+u*k)
    (r : v*v*x2 = (v*v-20*u*v+35*u*u)*c+2*u*v*k) :
    v*v*x2 - 2*v*v*x1 + (v*v-35*u*u)*x0 = 0 := by
  rw [r,p]
  have w := congrArg (fun s => 2*v*s) q
  have eq : 2*v*v*x1 = 2*v*((v-10*u)*c+u*k) := by
    change 2*v*(v*x1) = 2*v*((v-10*u)*c+u*k) at w
    rw [←Int.mul_assoc] at w
    exact w
  rw [eq]
  poly

-- At N=512, epsilon=1/8, all three predictions cannot be within 5%.
theorem obstruction512 (x0 x1 x2 target : Int) (h : 0 < target)
    (identity : 64*x2-128*x1+29*x0 = 0)
    (a : 20*x0 ≤ 21*target)
    (b : 19*target ≤ 20*x1)
    (c : 20*x2 ≤ 21*target) : False := by omega

-- Sharp lower bound attained by alternating residuals +35/221,−35/221,+35/221
theorem optimal512 (x0 x1 x2 target t : Int)
    (identity : 64*x2-128*x1+29*x0 = 0)
    (a : x0 ≤ target+t)
    (b : target-t ≤ x1)
    (c : x2 ≤ target+t) : 35*target ≤ 221*t := by omega

theorem attained512 : (64:Int)*256-128*186+29*256 = 0 := by decide

-- Off diagonal of (I-H)^(-2) on a link is 2*e.
theorem link_response (a r e : Int)
    (h : 3*(a*a) = 8*(e*r)) : 4*(2*(e*r)) = 3*(a*a) := by omega

-- Coefficients of (I-H)^(-2)(I-τ(I-H)) on H and H².
theorem filtered (t : Int) : 2*(1-t)+t = 2-t ∧ 3*(1-t)+2*t = 3-t := by omega
#print axioms dependency
#print axioms optimal512
end Layers
