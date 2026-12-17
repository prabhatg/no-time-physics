import Std
namespace Return
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))
-- Integer polynomial identities, with numerical factors cleared.
def stepP (t q p : Int) := p-2*t*q
def stepQ (t q p : Int) := q+2*stepP t q p
def twice (t q p : Int) := p*p+t*q*q-2*t*q*p
theorem square (t q p : Int) : twice t q p = (p-t*q)*(p-t*q)+t*(1-t)*q*q := by
  unfold twice
  poly
theorem work (t q p j : Int) :
    twice t q (p+j) - twice t q p = 2*j*(p-t*q) + j*j := by
  unfold twice
  poly
theorem symplectic (t q p r s : Int) :
    stepQ t q p * stepP t r s - stepP t q p * stepQ t r s = q*s-p*r := by
  unfold stepQ stepP
  poly
theorem conserved (t q p : Int) :
    twice t (stepQ t q p) (stepP t q p) = twice t q p := by
  unfold twice stepQ stepP
  poly
theorem trace (t : Int) : 1-4*t+1=2*(1-2*t) := by omega
theorem determinant (t : Int) : (1-4*t)*1-2*(-2*t)=1 := by omega
theorem recurrence (q p t : Int) :
    stepQ t (stepQ t q p) (stepP t q p)+q=2*(1-2*t)*stepQ t q p := by
  unfold stepQ stepP
  poly
theorem pRecurrence (q p t : Int) :
    stepP t (stepQ t q p) (stepP t q p)+p=2*(1-2*t)*stepP t q p := by
  unfold stepQ stepP
  poly
theorem pole (t : Int) : (1-2*t)*(1-2*t)+4*t*(1-t)=1 := by poly
theorem shear (q p : Int) : stepQ 0 q p=q+2*p ∧ stepP 0 q p=p := by
  simp [stepQ,stepP]
theorem shearAfter (q p n : Int) :
    stepQ 0 (q+2*n*p) p=q+2*(n+1)*p := by
  rw [(shear _ _).1]
  poly
theorem turn (s x y : Int) :
    x-2*s*y-2*s*(y+2*s*(x-2*s*y))+x=2*(1-2*s*s)*(x-2*s*y) := by poly
theorem longitudinal (x i j : Int) (curl : i=j) : x-2*(i-j)=x := by omega
theorem continuity (d j rho : Int) (g : d=rho) : d+j=rho+j := by omega
theorem boundary (a b c d : Int) : (a-b)+(b-c)+(c-d)+(d-a)=0 := by omega
-- M times the symmetric covariance numerator [[1,t],[t,t]]
theorem qp (t : Int) : (1-4*t)*t+2*t = (1-2*t)*t+2*t*(1-t) := by poly
theorem pp (t : Int) : -2*t*t+t=(1-2*t)*t := by poly
theorem comm (t : Int) : 2*t*(1-t)=(1-2*t)*t+t := by poly
theorem vacuum (t : Int) : 1*t-t*t=t*(1-t) := by poly
theorem weights (d : Int) : (1+d)*(1+d)-(1-d)*(1-d)=4*d := by poly
theorem noise (d : Int) : (1+d)*(1+d)+(1-d)*(1-d)=2*(1+d*d) := by poly
theorem strictLeak (n d : Int) (h : n<d) : (d-n)*(d-n)>0 :=
  Int.mul_pos (by omega) (by omega)
theorem resonant (m c : Int) (r : 2*m=3*c) : 2*m+c=4*c := by omega
theorem closedWork (e : Int) : e*e+e*e+(-e)*(-e)+(-e)*(-e)=4*e*e := by poly
theorem multiply (x y z : Int) : (x*y)*(x*z)=(x*x)*(y*z) := by poly
theorem cost (h n cap : Nat) (e : 0 < h) (s : cap < n) : cap < n*h := by
  have hh : n ≤ n*h := by simpa using Nat.mul_le_mul_left n e
  omega
theorem silent (a n : Nat) (h : n>0) : (0:Nat)^n*a=0 := by
  cases n with
  | zero => omega
  | succ n => simp [Nat.pow_succ]
theorem duration (n : Nat) : 16^(n+1)=16^n*16 := Nat.pow_succ 16 n
theorem efficiency (n p : Nat) : p*16^(n+1)=p*16^n*16 := by rw [duration,Nat.mul_assoc]
theorem phase (u v c : Int) : (u+c)-(v+c)=u-v := by omega
-- A finite impulse pays the difference in the quadratic invariant.
theorem powerStep (t q p j : Int) :
  twice t (stepQ t q (p+j)) (stepP t q (p+j)) - twice t q p =
    2*j*(p-t*q)+j*j := by
  rw [conserved, work]
theorem grams (u v x y : Int) :
    (u*x+v*y)*(u*x+v*y)+(u*y-v*x)*(u*y-v*x) =
    (u*u+v*v)*(x*x+y*y) := by poly
theorem ellipsoid (t q p : Int) :
    twice t q p=twice t (-q) (-p) := by unfold twice; poly
theorem siteEnergy (a b c : Int) :
    (a+b+c)*(a+b+c)-(a+b)*(a+b)-c*c=2*(a+b)*c := by poly
-- Algebraic group delay, 4 |v|² ≤ 1 follows if ∑x_i²≥(∑x_i)²/4.
theorem direction (x y z : Int) :
    3*(x*x+y*y+z*z)-(x+y+z)*(x+y+z)=
    (x-y)*(x-y)+(y-z)*(y-z)+(x-z)*(x-z) := by poly
theorem radial (x y z : Int) :
    4*(x*x+y*y+z*z)-(x+y+z)*(x+y+z)=
    (x-y)*(x-y)+(y-z)*(y-z)+(x-z)*(x-z)+x*x+y*y+z*z := by poly
theorem visibility (v : Int) : (v*v)*(v*v)=v^4 := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.mul_assoc]
-- h is the (scaled) mode energy, s the sine of the return phase.
theorem echo (m x s h : Int) (sinLaw : s=2*h) :
  2*m*h*(1-x)=m*s-m*s*x := by rw [sinLaw]; poly
theorem sineRec (s x c y : Int) : (s*x+c*y)-(-s*x+c*y)=2*s*x := by poly
theorem residual (c s : Int) (circle : c*c+s*s=1) :
  (1-c)*(1-c)+s*s=2*(1-c) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega
theorem mergeEcho (a b c d e f : Int)
    (u : 2*a=2*b-c) (v : 2*d=2*e-f) : 2*(a+d)=2*(b+e)-(c+f) := by omega
theorem doubled (s t d : Int) (u : s=2*d) (v : t=2*d) : s=t := by omega
#print axioms square
#print axioms work
#print axioms symplectic
#print axioms conserved
#print axioms trace
#print axioms determinant
#print axioms recurrence
#print axioms pRecurrence
#print axioms pole
#print axioms shear
#print axioms shearAfter
#print axioms turn
#print axioms longitudinal
#print axioms continuity
#print axioms boundary
#print axioms qp
#print axioms pp
#print axioms comm
#print axioms vacuum
#print axioms weights
#print axioms noise
#print axioms strictLeak
#print axioms resonant
#print axioms closedWork
#print axioms multiply
#print axioms cost
#print axioms silent
#print axioms duration
#print axioms efficiency
#print axioms phase
#print axioms powerStep
#print axioms grams
#print axioms ellipsoid
#print axioms siteEnergy
#print axioms direction
#print axioms radial
#print axioms visibility
#print axioms echo
#print axioms sineRec
#print axioms residual
#print axioms mergeEcho
#print axioms doubled
end Return
