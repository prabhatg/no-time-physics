import Std
namespace Readout

-- Exact counts in units of 1/32 cycle. No wall clock.
def inBand (x target : Int) := target-1 ≤ x ∧ x ≤ target+1

theorem separated {x a b : Int} (h : a+2 < b) (i : inBand x a) :
    ¬ inBand x b := by
  unfold inBand at *
  omega

theorem halfGuard {x : Int} (a : inBand x 16) : ¬ inBand x 0 := by
  unfold inBand at *
  omega

theorem missingCycle {x : Int} (a : inBand x 16) :
    ¬ inBand (x-32) 16 := by
  unfold inBand at *
  omega

theorem offset (p q c : Int) : (p+c)-(q+c) = p-q := by omega

theorem alias (x : Int) : (x+32)%32 = x%32 := by omega

theorem capacity (h : Nat) (a : 1 ≤ h) (b : h ≤ 2) :
    h*1056 + 1 < 2^12 := by omega

theorem guardSum {a b c : Int} (x : -1 ≤ a ∧ a ≤ 1)
    (y : -1 ≤ b ∧ b ≤ 1) (z : -2 ≤ c ∧ c ≤ 2) :
    -4 ≤ b-a+c ∧ b-a+c ≤ 4 := by omega

theorem pythagoras (k : Int) : (k*k+1)*(k*k+1) =
    (k*k-1)*(k*k-1)+(2*k)*(2*k) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.one_mul,Int.mul_one,
    Int.mul_assoc]
  rw [show (2:Int)*(k*(2*k))=4*(k*k) by
    rw [show (4:Int)=2*2 by decide]
    ac_rfl]
  omega

theorem chosenRatio : (4226:Nat)^2 = 4224^2 + 130^2 := by decide
theorem chosenDrift : (1056:Nat)*(4226-4224)*2 = 4224 := by decide
theorem exactHalf (k n : Int) (h : k*k-1=4*n) :
    2*n*((k*k+1)-(k*k-1))=k*k-1 := by
  rw [show k*k+1-(k*k-1)=2 by omega,Int.mul_comm (2*n),← Int.mul_assoc]
  omega

theorem fastMode : (2*1056*32+7:Nat)^2 * 4224^2 <
    ((2*4224)^2+130^2)*(1056*32)^2 ∧
    ((2*4224)^2+130^2)*(1056*32)^2 < (2*1056*32+9)^2*4224^2 := by decide

theorem identicalLaunch (physical rival : Int) (a : inBand physical 16)
    (b : inBand rival 0) : physical ≠ rival := by
  unfold inBand at *
  omega

theorem opposedPorts {x y : Int} (h : inBand x 16) (k : inBand y 0) :
    14 ≤ x-y ∧ x-y ≤ 18 := by
  unfold inBand at *
  omega

theorem eighth (n : Int) (h : (5*n)%8=0) : n%8=0 := by omega

theorem sumShift (x y z : Int) : (y-x)+(z-y)=z-x := by omega
theorem block {a b k : Int} (h : 8*k-5*64=a-b) (x : 0 ≤ a ∧ a ≤ 15)
    (y : 0 ≤ b ∧ b ≤ 15) : 39 ≤ k ∧ k ≤ 41 := by omega

#print axioms separated
#print axioms halfGuard
#print axioms missingCycle
#print axioms offset
#print axioms alias
#print axioms capacity
#print axioms guardSum
#print axioms pythagoras
#print axioms chosenRatio
#print axioms chosenDrift
#print axioms exactHalf
#print axioms fastMode
#print axioms identicalLaunch
#print axioms opposedPorts
#print axioms eighth
#print axioms sumShift
#print axioms block
end Readout
