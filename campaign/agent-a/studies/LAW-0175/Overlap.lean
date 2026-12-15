import Std
namespace Overlap
set_option maxHeartbeats 4000000
macro "norm175" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Scaled integer identities also apply to rationals after clearing denominators.
theorem halfIntervals (f g u v : Int) (a : 10*f = -u-6*v)
    (b : 10*g = 4*u-6*v) : u=2*(g-f) ∧ 6*v= -10*f-u := by omega
theorem waist (u v vol area : Int) (h : 15*vol=2*u+12*v)
    (j : 2*area=2*v-vol) : 15*area= -u+9*v := by omega
theorem normalize (x y v d : Int) (a : y=v*d) (b : x=d-1)
    : y-v=v*x := by subst y; subst x; norm175
theorem traceShift (u v : Int) : u-9*v= -6*v+(u-3*v) := by omega
theorem traceStress (a b c d r : Int) (h : a+r=b) (j : c+r=d) :
    a-c=b-d := by omega
theorem traceConflict (a b c d r : Int) (h : a+r=b) (j : c+r=d)
    (n : a=b) : r=0 ∧ c=d := by omega
theorem nullGeometry (u v : Int) (h : u=3*v) : -u+9*v=6*v := by omega
theorem constantTrace (g t l : Int) (h : 4*g=4*t+l) :
    l=4*(g-t) := by omega
theorem normMatch (c a w p : Int) (h : 12*(c*a)=w) (k : w=24*p) :
    c*a=2*p := by omega
theorem noInt (w : Int) (a : 7539 ≤ 100*w) (b : 100*w ≤ 7540) :
    False := by omega
theorem susy (c v : Int) : 2*c+(c+v)-4*v=3*(c-v) := by omega
theorem neutral (j : Int) (lo : 75 ≤ 54+3*j) (hi : 54+3*j < 78) :
    j=7 := by omega
theorem ward (a b c d : Int) (h : a+b=0) (i : b+c=0) (j : c+d=0) :
    b= -a ∧ c=a ∧ d= -a := by omega
theorem reverseTrace (x t : Int) : 2*(2*x-t)-(2*t-4*t)=4*x := by omega
theorem nullCut (x y z : Int) :
    (x*x+y*y+z*z+z*z)+(x*x+y*y+z*z+z*z)-(x+y)*(x+y)=(x-y)*(x-y)+z*z+z*z+z*z+z*z := by norm175
theorem transverse (x y z : Int) (h : z=x+y) :
    z*x-x*x-y*x=0 := by subst z; norm175
theorem polyProject (a b : Int) :
    (a-b)*(a-b)-a*a=b*(b-a-a) := by norm175
theorem axial (x y z : Int) : (x+y+z-z)*(x+y+z-z)=(x+y)*(x+y) := by simp
theorem oddPositive (x a : Int) (h : 0 < x) (b : 0 ≤ a*x) (c : 0 ≤ -(a*x)) :
    a=0 := by
  have t : a*x=0 := by omega
  rcases Int.mul_eq_zero.mp t with u|v <;> omega
theorem twoWaves (x y s : Int) : (s+y)-(s+x)=y-x := by omega
theorem cfl (k : Int) (a : 0 ≤ k) (b : k ≤ 12) :
    -8<8-k ∧ 8-k≤8 := by omega
theorem wronskian (a b c d e : Int) :
    (a*b-c)*d-b*(a*d-e)=b*e-c*d := by norm175
-- Zero outside the front propagates for any local homogeneous recurrence.
theorem waveFront (D : Nat → Nat → Int)
    (z : ∀ r, D 0 r=0) (seed : ∀ r, 2<r → D 1 r=0)
    (recStep : ∀ n r, 0<r → D n r=0 →
      (∀ j, r≤j+1 → j≤r+1 → D (n+1) j=0) → D (n+2) r=0) :
    ∀ n r, n+1<r → D n r=0 := by
  suffices aux : ∀ n, (∀ r, n+1<r → D n r=0) ∧
                         (∀ r, n+2<r → D (n+1) r=0) from fun n => (aux n).1
  intro n
  induction n with
  | zero => exact ⟨fun r _ => z r,seed⟩
  | succ n ih =>
    refine ⟨ih.2, ?_⟩
    intro r hr
    apply recStep n r (by omega) (ih.1 r (by omega))
    intro j hj _
    exact ih.2 j (by omega)
theorem graph (n r : Nat) (h : n≥1) (k : 2*n<r) : n+1<r := by omega
theorem weylSwap (p q a b : Int) (h : p=q) :
    a*b*p=b*a*q := by subst p; norm175
theorem additivePhase (p q r : Int) : p-q+(q-r)=p-r := by omega
theorem antisymmetric (p q : Int) : p-q= -(q-p) := by omega
theorem secondDifference (x v : Int) : x-2*(x+v)+(x+2*v)=0 := by omega
theorem shot (x y z : Int) :
    (x-2*y+z)*(x-2*y+z)=x*x+4*(y*y)+z*z-4*(x*y)+2*(x*z)-4*(y*z) := by
  have h4 (n : Int) : 4*n=n+n+n+n := by omega
  have h2 (n : Int) : 2*n=n+n := by omega
  simp only [h4,h2]
  norm175
theorem floorTest (p r w : Int) (a : p<r*w) (b : w≤0) (c : r≥0) (d : p≥0) :
    False := by
  have h := Int.mul_nonpos_of_nonneg_of_nonpos c b
  omega
theorem bandPower (a b : Int) : (b-a)*(b+a)=b*b-a*a := by norm175
theorem shiftVolume (a b c n : Int) : (a+c*n)-(b+c*n)=a-b := by omega
theorem conserved (m g l t : Int) (a : g+l=t) (b : g+m=t) : m=l := by omega
theorem gram (p q x y : Int) :
    (p-x)*(p-x)-(q-x)*(q-x)-(p-y)*(p-y)+(q-y)*(q-y)=
    -( (p-q)*(x-y)+(p-q)*(x-y) ) := by norm175
#print axioms halfIntervals
#print axioms waist
#print axioms normalize
#print axioms traceShift
#print axioms traceStress
#print axioms traceConflict
#print axioms nullGeometry
#print axioms constantTrace
#print axioms normMatch
#print axioms noInt
#print axioms susy
#print axioms neutral
#print axioms ward
#print axioms reverseTrace
#print axioms nullCut
#print axioms transverse
#print axioms polyProject
#print axioms axial
#print axioms oddPositive
#print axioms twoWaves
#print axioms cfl
#print axioms wronskian
#print axioms waveFront
#print axioms graph
#print axioms weylSwap
#print axioms additivePhase
#print axioms antisymmetric
#print axioms secondDifference
#print axioms shot
#print axioms floorTest
#print axioms bandPower
#print axioms shiftVolume
#print axioms conserved
#print axioms gram
end Overlap
