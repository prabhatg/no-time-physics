import Std
namespace Ring
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Compact characters after restoring the endpoint matter phase.
theorem gauss (k l : Int) :
   (k + (l-k) - l = 0) ∧ (l + (k-l) - k = 0) := by omega

theorem twoPaths (k l q : Int) : (l - (k + q) = (l-q)-k) := by omega

theorem negativeOnPhysical (negative positive : Int) (n : negative < 0)
    (p : 0 < positive) : negative * positive < 0 := by
  have h := Int.mul_pos (show 0 < -negative by omega) p
  rw [Int.neg_mul] at h
  omega

theorem curvature (x : Int) : 20*25*x-11*16*x-9*36*x = 0 := by omega

-- A stationary state evaluated by any one readout has the same label at every step.
theorem invariant {X Y : Type} (U : X → X) (read : X → Y)
    (rho : X) (h : U rho = rho) (n : Nat) :
    read (Nat.rec rho (fun _ x => U x) n) = read rho := by
  have q : Nat.rec rho (fun _ x => U x) n = rho := by
    induction n with
    | zero => rfl
    | succ n ih => exact (congrArg U ih).trans h
  rw [q]

theorem variance (x y p q : Int) :
 (p+q)*(p*x*x+q*y*y)-(p*x+q*y)*(p*x+q*y)=p*q*(x-y)*(x-y) := by poly

theorem bandwidth (x : Int) :
  27*(1+x)*(1+x)*(1+x)*(1+x)-256*x =
   (3*x-1)*(3*x-1)*(3*x*x+14*x+27) := by poly

theorem tagBalance (s d l t : Int) (h : l+s=t) :
  2*(s+d)+2*(s-d)+4*l=4*t ∧ s+d+(s-d)=2*s := by omega

#print axioms invariant
#print axioms variance
#print axioms bandwidth
end Ring
