import Std
open Std.Internal
namespace Recoil
set_option maxHeartbeats 4000000
-- Integer coefficients after clearing common denominators. Singlet coordinates
-- (probe, per-brane stack) have mass metric diag(1,n).
def star (n x y : Int) : Int × Int := (8*(n*(x-y)),8*(y-x))
theorem center (n x : Int) : star n x x = (0,0) := by simp [star]
theorem shift (n x y t : Int) : star n (x+t) (y+t) = star n x y := by
  unfold star
  rw [show x+t-(y+t)=x-y by omega, show y+t-(x+t)=y-x by omega]
theorem relative (n : Int) : star n n (-1) = (8*((n+1)*n),-8*(n+1)) := by
  unfold star
  rw [show n- -1=n+1 by omega, Int.mul_comm n (n+1)]
  simp only [Int.mul_add,Int.mul_sub,Int.mul_one]
  congr 1 <;> omega
theorem conserved (n x y : Int) : (star n x y).1 + n*(star n x y).2=0 := by
  change 8*(n*(x-y))+n*(8*(y-x))=0
  rw [← Int.mul_assoc n, Int.mul_comm n 8,Int.mul_assoc]
  rw [← Int.mul_add, ← Int.mul_add, show x-y+(y-x)=0 by omega]
  simp
theorem noPureProbe (n : Int) (h : n>0) : n>0 ∧ (star n 1 0).2 ≠ 0 := by exact ⟨h, by change (8:Int)*(0-1) ≠ 0; decide⟩
theorem projection (n : Int) : (star n 1 0).1=8*n := by simp [star]
theorem decompose (n x y : Int) : ((n+1)*x,(n+1)*y) = ((x+n*y)+n*(x-y),(x+n*y)-(x-y)) := by
  simp only [Int.add_mul,Int.one_mul,Int.mul_sub]; congr 1 <;> omega
theorem relativeNorm (n : Int) : n*n+n*((-1)*(-1))=n*(n+1) := by
  simp [Int.mul_add]
theorem spectralWeight (n : Int) : 8*(n*(n+1))=8*(n*n)+8*n := by
  rw [Int.mul_add,Int.mul_one,Int.mul_add]
def dd (n : Int) := 8*n+6
theorem pinned (n : Int) : dd n-(star n 1 0).1=6 := by rw [projection]; unfold dd; omega
theorem mobile (n : Int) : dd n-8*(n+1)= -2 := by unfold dd; omega
theorem excess (n : Int) : -(dd n) - (-8*(n+1))=2 := by unfold dd; omega
theorem notSmallEnough (n : Int) (h : n≥1) : dd n>0 ∧ dd n<8*(n+1) := by unfold dd; omega
theorem robustness (u v t : Int) (h : u-v<2*t) : -2*t+u-v<0 := by omega
theorem arbitraryN (d n : Int) :
    4*(d*n)+6*(d-1)-4*(d*(n+1))=2*(d-3) := by
  rw [Int.mul_add d,Int.mul_one];omega
-- 8a_full = 2*d*n*n + 4*(d-1)*n. Subtract one free pair.
def full (d n : Int) := 2*(d*(n*n))+4*((d-1)*n)
theorem anomaly (d n : Int) : full d (n+1)-full d n-2=4*(d*n)+6*(d-1) := by
  unfold full
  simp only [Int.add_mul,Int.mul_add,Int.mul_one,Int.one_mul]
  omega
theorem zeroRelative (d : Int) : 2*(d-3)=0 ↔ d=3 := by omega
theorem positiveDoesNotOrder (x : Int) (h : x>0) :
    ∃ b c : Int, b≥0 ∧ c≥0 ∧ x-b>0 ∧ x-c<0 := by
  exact ⟨0,x+1,by omega⟩
theorem D4 : (10:Rat)/3 + 8/3=6 ∧ (10:Rat)/3 + 2/3=4 := by decide

#print axioms center
#print axioms shift
#print axioms relative
#print axioms conserved
#print axioms noPureProbe
#print axioms projection
#print axioms decompose
#print axioms relativeNorm
#print axioms spectralWeight
#print axioms pinned
#print axioms mobile
#print axioms excess
#print axioms notSmallEnough
#print axioms robustness
#print axioms arbitraryN
#print axioms anomaly
#print axioms zeroRelative
#print axioms positiveDoesNotOrder
#print axioms D4
end Recoil
