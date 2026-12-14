import Std
namespace Readout
-- Integer or common-denominator quantities. No floating point axioms.
theorem reflection (K wz r : Int) :
    (K+r*(1+wz)) - (K-r*(1-wz)) = 2*r := by
  simp only [Int.mul_add,Int.mul_sub,Int.mul_one]
  omega

theorem railSum (p q : Int) :
    (p*p-q*q)*(p*p-q*q)+(2*(p*q))*(2*(p*q))=(p*p+q*q)*(p*p+q*q) := by
  have swap : p*q*(p*q) = p*p*(q*q) := by ac_rfl
  have two : 2*(p*q)*(2*(p*q)) = 4*(p*q*(p*q)) := by
    rw [show (4:Int) = 2*2 by decide]
    ac_rfl
  rw [two, swap]
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_add,Int.add_mul,Int.mul_comm (q*q) (p*p)]
  omega

theorem transverse (s d t : Int) (hs : 0 < s)
    (unit : d*d+t*t = s*s) (keep : 9999*s ≤ 10000*d) :
    100000000*(t*t) ≤ 19999*(s*s) := by
  have h := Int.mul_self_le_mul_self (by omega : 0 ≤ 9999*s) keep
  have a : 9999*s*(9999*s) = 99980001*(s*s) := by
    rw [show (99980001:Int)=9999*9999 by decide]
    ac_rfl
  have b : 10000*d*(10000*d) = 100000000*(d*d) := by
    rw [show (100000000:Int)=10000*10000 by decide]
    ac_rfl
  omega

theorem measured (t z : Int) (pos : 0 ≤ z) (strength : z ≤ t) :
    z*z ≤ t*t := Int.mul_self_le_mul_self pos strength

-- Acts also on formal sums in a noncommutative algebra after distributing.
theorem contrast (p q r v : Int) :
    p+q+r-v=2*p+(r-v-p+q) := by omega

-- s is the unit and w represents S times s^2. 4 times 6/5 gives 24/5.
theorem onePort (s t w : Int) (hs : 0 < s)
    (small : 100000000*(t*t) ≤ 19999*(s*s))
    (product : 25*(w-2*(s*s)) ≤ 576*(t*t)) :
    10000*w < 20047*(s*s) := by
  have h := Int.mul_self_le_mul_self (by decide : (0:Int) ≤ 1) (show 1 ≤ s by omega)
  omega

def total (x n : Nat) := x+n
theorem paid (x n : Nat) : total x (n+1)=total (x+1) n := by
  unfold total
  omega
theorem phaseCommon {α : Type} (F : Nat → Nat → Int → α) (x n y m : Nat) (k : Int) :
    F (total x (n+1)) (total y (m+1)) k =
    F (total (x+1) n) (total (y+1) m) k := by rw [paid,paid]

theorem detuning (gap step x n : Int) :
    gap*(x+1)+step*n-(gap*x+step*(n+1))=gap-step := by
  simp only [Int.mul_add,Int.mul_one]
  omega

theorem work (e f g : Int) : (f-e)+(g-f)=g-e := by omega
theorem recordError (a b target : Int) (small : a-target ≤ 1) (large : 2 < a-b) :
    1 < target-b := by omega
theorem travel (τ N t front : Int) (pos : 0<N) (budget : τ ≤ N*t) (early : t<front) :
    τ < N*front := Int.lt_of_le_of_lt budget (Int.mul_lt_mul_of_pos_left early pos)

#print axioms reflection
#print axioms railSum
#print axioms transverse
#print axioms measured
#print axioms contrast
#print axioms onePort
#print axioms paid
#print axioms phaseCommon
#print axioms detuning
#print axioms work
#print axioms recordError
#print axioms travel
end Readout
