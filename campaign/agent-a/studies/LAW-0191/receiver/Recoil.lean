import Std
namespace Recoil
set_option maxHeartbeats 8000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Cleared energy balance under a common rest frequency
def shell (a b e u r k x : Int) :=
  2*x+(b-1)*x*x+(a-b)*u*u - 2*(e-b*r)*k+(1-b)*k*k

theorem angular (a b e u v x : Int) :
    shell a b e u u (x*(v+u)) x - shell a b e u (-u) (x*(v-u)) x =
    4*u*x*((1+(b-1)*(1-x))*v-e) := by
  unfold shell
  poly

theorem productNull (a b u v x : Int) :
    shell a b ((1+(b-1)*(1-x))*v) u u (x*(v+u)) x =
    (a-b)*u*u - 2*x*(b-1)*(1-x) +
    (-2*x*b+(b-1)*x*x)*(v*v-u*u-1) := by
  unfold shell
  poly

theorem isolate (w b x : Int) :
    (1+(b-1)*(1-x))*(1+(b-1)*(1-x))*(1+w) - (1+b*w+2*x*(b-1)*(1-x)) =
    (b-1)*((1+b+b*w)*(1-x)*(1-x)-w*x*x) := by poly

-- Sign of this last bracket after x = X/R, b = B/R, w = W/T
theorem sign (X R W B T : Nat) (h : 2*X < R) (q : 0<T) (v : W ≤ T) :
    R*W*X*X < ((R+B)*T+B*W)*(R-X)*(R-X) := by
  have b : X < R-X := by omega
  have d : R*W ≤ (R+B)*T+B*W := Nat.le_trans (Nat.mul_le_mul (show R ≤ R+B by omega) v) (by omega)
  have c : 0 < (R+B)*T+B*W := by
    have : 0 < (R+B)*T := Nat.mul_pos (by omega) q
    omega
  calc
    _ ≤ ((R+B)*T+B*W)*(R-X)*X := Nat.mul_le_mul_right X (Nat.mul_le_mul d (by omega))
    _ < _ := Nat.mul_lt_mul_of_pos_left b (Nat.mul_pos c (by omega))

theorem unitSpeed (B R F : Int) (h : 0<F) (e : (B-R)*F = 0) : B=R := by
  by_cases hi : B-R>0
  · have := Int.mul_pos hi h
    omega
  by_cases lo : B-R<0
  · have := Int.mul_lt_mul_of_pos_right lo h
    omega
  omega

theorem doppler (p g : Int) : (g+p)*(g-p)=g*g-p*p := by poly

theorem recover (t l : Int) : (t-l)+(t+l)=2*t ∧ (t+l)-(t-l)=2*l := by omega

theorem impulse (a b k : Int) : (a-k)*(a-k)-(b-k)*(b-k)=(a-b)*(a+b-2*k) := by poly

theorem weights (n t m : Int) : m+(n-t-m)+t=n := by omega

theorem detuning (t l d : Int) : (t+d)-(l+d)=t-l := by omega

#print axioms productNull
#print axioms isolate
#print axioms sign
end Recoil
