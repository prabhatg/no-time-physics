import Std
namespace Spectral
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

def moment (k : Nat) : Int :=
  (-7275575407020375)*(0:Int)^k +
  (15690842667089920)*(2:Int)^k +
  (-15615766864855040)*(7:Int)^k +
  (14295924995067716)*(16:Int)^k +
  (-15011432503936000)*(28:Int)^k +
  (15315136942178304)*(41:Int)^k +
  (-14392210913148640)*(56:Int)^k +
  (14392210913148640)*(72:Int)^k +
  (-15315136942178304)*(87:Int)^k +
  (15011432503936000)*(100:Int)^k +
  (-14295924995067716)*(112:Int)^k +
  (15615766864855040)*(121:Int)^k +
  (-15690842667089920)*(126:Int)^k +
  (7275575407020375)*(128:Int)^k
theorem vanish (k : Nat) (h : k < 13) : moment k = 0 := by
  have cases : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 ∨ k=5 ∨ k=6 ∨ k=7 ∨ k=8 ∨ k=9 ∨ k=10 ∨ k=11 ∨ k=12 := by omega
  rcases cases with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide

theorem separates : 0 < moment 13 := by decide

-- Integrate a polynomial using its coefficient list and the moments above.
def integrate : Nat → List Int → Int
  | _, [] => 0
  | j, a::as => a*moment j + integrate (j+1) as

theorem nullPoly (as : List Int) (j : Nat) (h : as.length + j ≤ 13) :
    integrate j as = 0 := by
  induction as generalizing j with
  | nil => rfl
  | cons a as ih =>
    simp only [List.length_cons] at h
    rw [integrate, vanish j (by omega), ih (j+1) (by omega)]
    simp

theorem bothImages (i : Nat) (h : i ≤ 12) (f b : Int) :
    f * moment i + b * moment (12-i) = 0 := by
  rw [vanish i (by omega), vanish (12-i) (by omega)]
  simp

theorem variance (a b x y : Int) :
 (a*x*x+b*y*y)*(a+b)-(a*x+b*y)*(a*x+b*y) = a*b*(x-y)*(x-y) := by poly

#print axioms vanish
#print axioms separates
#print axioms nullPoly
#print axioms bothImages
#print axioms variance
end Spectral
