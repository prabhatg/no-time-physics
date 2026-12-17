import Std
namespace Face
set_option maxHeartbeats 5500000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

def loop (a b c d : Int) := a+b-(c+d)

-- Two routes from x to m through y and z
theorem gauge (a b c d x y z m : Int) :
    loop (a+y-x) (b+m-y) (c+z-x) (d+m-z)=loop a b c d := by
  simp [loop];omega

-- Complete an open charged correlator with the return line.
theorem compensated (start finish particle battery : Int) :
    particle + (finish-start) + (battery+(start-finish)) = particle+battery := by omega

-- Discrete second derivative of the charge factor times its conjugate.
theorem contact (p q : Int) :
    -p*p-q*q+2*p*q= -(p-q)*(p-q) := by poly

-- Fourier mode j. Move both the gauge prior and the matter phase.
theorem allshift (j w : Int) : -j*j*w-j*j*w+2*j*j*w=0 := by poly

-- Relative changes in local state insertion for two radial distributions.
theorem first (j : Int) : 2*(j+1)=(2*j+1)+1 := by omega
theorem second (j : Int) : (j+1)*(j+1)-(2*j+1)=j*j := by poly
theorem matched (p q s t : Int) (h : p=q*t) :
    s+4*p+q=s+3*p+q+t*q := by rw [Int.mul_comm t q, ← h];omega

theorem uniform (a b c d f : Int) :
    loop (a+f) (b+f) (c+f) (d+f) = loop a b c d := by simp[loop];omega

-- A fixture for the strict secondary contrast in parts per billion.
theorem gap : 100 * 752497502 < 99 * (10^9 : Nat) := by decide
#print axioms gauge
#print axioms contact
#print axioms matched
end Face
