import Std
namespace Response
set_option maxHeartbeats 4000000
macro "norm174" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- A finite weighted phase alphabet. All quantities with a common rational scaling.
def defect (l : List (Int × Int × Int)) :=
 (l.map (fun t => t.1*t.2.1)).sum
def imag (l : List (Int × Int × Int)) :=
 (l.map (fun t => t.1*t.2.2)).sum
theorem positiveSum (l : List (Int × Int × Int)) (k : Int)
 (h : ∀ t ∈ l, 0 ≤ t.1 ∧ -(k*t.2.1) ≤ t.2.2 ∧ t.2.2 ≤ k*t.2.1) :
 -(k*defect l) ≤ imag l ∧ imag l ≤ k*defect l := by
 induction l with
 | nil => simp [defect,imag]
 | cons x l ih =>
    have e := h x (by simp)
    have g := ih (by intro t ht; exact h t (by simp [ht]))
    have m := Int.mul_le_mul_of_nonneg_left e.2.1 e.1
    have n := Int.mul_le_mul_of_nonneg_left e.2.2 e.1
    rw [Int.mul_neg,Int.mul_left_comm] at m
    rw [Int.mul_left_comm] at n
    unfold defect imag at *
    simp only [List.map_cons,List.sum_cons,Int.mul_add]
    omega
theorem phaseChord (u v t : Int) (h : u*u+v*v=t*t) :
 (t-u)*(t-u)+v*v=t*(t-u)+t*(t-u) := by
 have g : (t-u)*(t-u)+v*v-(t*(t-u)+t*(t-u))=u*u+v*v-t*t := by norm174
 omega
theorem noSlope (k r s : Int) (h : r=0) (a : - (k*r) ≤ s) (b : s ≤ k*r) : s=0 := by
 subst r
 simp at a b
 omega
theorem signedFlux (p q c : Int) : p*c-q*c=(p-q)*c := by norm174
theorem splitFlux (p q r s : Int) : (p+q)*(r-s)=p*r+q*r-p*s-q*s := by norm174
theorem phaseDispersion (a b c : Int) :
 ((a+b)*(a+b)-(a-b)*(a-b))*c =
 a*b*c+a*b*c+a*b*c+a*b*c := by norm174
theorem derivativeLoss (a b : Int) : (a-b)*(a-b)=a*a-a*b-a*b+b*b := by norm174
theorem phaseRepair (u v a b : Int) :
 (u*u+v*v)*(a*a+b*b)=(u*a-v*b)*(u*a-v*b)+(u*b+v*a)*(u*b+v*a) := by norm174
-- Ordered Weyl algebra in doubled central coordinates.
structure Kick where
 x : Int
 p : Int
 z : Int
def append (a b : Kick) : Kick :=
 ⟨a.x+b.x,a.p+b.p,a.z+b.z+a.x*b.p-a.p*b.x⟩
def pulse (a b : Int) : Kick := ⟨a,b,0⟩
theorem assoc (a b d : Kick) :
 append (append a b) d = append a (append b d) := by
 simp only [append,Kick.mk.injEq]
 exact ⟨by omega,by omega,by norm174⟩
theorem commute (a b : Kick) (h : a.x*b.p=a.p*b.x) :
 append a b = append b a := by
 have g : b.x*a.p=b.p*a.x := by rw [Int.mul_comm b.x,Int.mul_comm b.p,h]
 simp only [append,Kick.mk.injEq]
 omega
theorem reciprocal (a b : Int) :
 append (append (append (pulse a 0) (pulse 0 b)) (pulse (-a) 0)) (pulse 0 (-b)) =
 ⟨0,0,a*b+a*b⟩ := by
 simp only [append,pulse,Kick.mk.injEq,Int.zero_add,Int.add_zero,Int.mul_zero,Int.zero_mul,Int.mul_neg,Int.neg_mul]
 simp only [Int.mul_comm]
 omega
theorem phaseReverse (a b c d : Int) : a*d-b*c= -(c*b-d*a) := by norm174
theorem pairPhase (a b u v : Int) : a*b-u*v + u*b-v*a=(b-v)*(a+u) := by norm174
theorem equalHistories (a b : Int) : a*b-a*b+a*b-b*a=0 := by norm174
theorem twoWay (a b u v : Int) :
 (b-v)*(a+u)+(a-u)*(b+v)=a*b+a*b-u*v-u*v := by norm174
theorem noiseClosed (q x : Int) : q*x+q*(-x)=0 := by norm174
theorem squarePos (t : Int) : 0 ≤ t*t := by
 by_cases h : 0 ≤ t
 · exact Int.mul_nonneg h h
 · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
theorem loopCost (a b : Int) (p : 0<a*b) : 0<a*a+b*b := by
 have h := squarePos (a-b)
 have g : (a-b)*(a-b)=a*a-a*b-a*b+b*b := by norm174
 omega
theorem residual (a e : Int) : a-(1+e)*a= -(e*a) := by norm174
theorem linearV (a b k : Int) : a*b*k-b*a*k=0 := by norm174
theorem amgm (x y q : Int) (h : q*q ≤ x*y) :
 q*q+q*q+q*q+q*q ≤ (x+y)*(x+y) := by
 have g : (x+y)*(x+y)=(x-y)*(x-y)+(x*y+x*y+x*y+x*y) := by norm174
 have := squarePos (x-y)
 omega
theorem reciprocalBound (a b c d z : Int) (g : a+b≥z) (h : c+d≥z) :
 a+b+c+d≥z+z := by omega
theorem uncertainty (a b c d : Int) :
 (a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d)=(a*d-b*c)*(a*d-b*c) := by norm174
theorem partialTranspose (p q : Int) :
 (p+q)*(p+q)=p*p+p*q+p*q+q*q := by norm174
theorem vacuumBudget (a b : Int) (u : a ≤ 5) (v : b ≤ 5) : a+b ≤ 10 := by omega
theorem mixtureGain (x y u v : Int) :
 x*u-x*v+y*v-y*u=(x-y)*(u-v) := by norm174
theorem traceGap (t m n : Int) (x : t≥135) (y : m≤121)
 (h : n≥t-m) : n≥14 := by omega
-- Linearized spin-two source tests, TT contraction and trace reverse.
theorem nullTT (a b d : Int) :
 (a*a+b*b+d*d+d*d)+(a*a+b*b+d*d+d*d)-(a+b)*(a+b)
 = (a-b)*(a-b)+d*d+d*d+d*d+d*d := by norm174
theorem pureTrace (a : Int) :
 (a*a+a*a+a*a)+(a*a+a*a+a*a)-(a+a+a)*(a+a+a)= -(a*a+a*a+a*a) := by norm174
theorem tensorIdent (x y : Int) (h : x+x=y) : y-x=x := by omega
theorem traceInvolution (a t : Int) : a+a-t-(-t)=a+a := by omega
theorem nullWard (k w j : Int) : -w*(k*j)+k*(w*j)=0 := by norm174
theorem waveSign (t z : Int) : (t-z)*(t+z)=t*t-z*z := by norm174
theorem RicciWeights (t z : Int) : t*(-1)+z=z-t := by omega
theorem shear (a b : Int) : (a+b)*(a+b)-a*a-b*b=a*b+a*b := by norm174
theorem commonGauge (a b s t : Int) : (a+s)*t-(b+s)*t=(a-b)*t := by norm174
theorem globalShift (n v w p : Int) : (n-v)*p-(n-w)*p=(w-v)*p := by norm174
theorem smearingVolume (a n m : Int) : a*(n-m)=a*n-a*m := by norm174
theorem Higgs (x y : Int) : 4*(y-6*x)+45*y-48*y=y-24*x := by omega
theorem mixtureXi (b x y r : Int) : b*x+(r-b)*y=r*y+b*(x-y) := by norm174
theorem fourPass (a : Int) : (a*a)*(a*a)=a*a*a*a := by norm174
theorem independentFlip (p q : Int) : p*(1-q)+(1-p)*q=p+q-p*q-p*q := by norm174
theorem flagMoment (p a b : Int) : (1-p)*a+p*b=a+p*(b-a) := by norm174
theorem linkedPower (a b : Int) : (a*b)*(a*b)=a*a*(b*b) := by norm174
theorem doubleTime (a b : Int) : a*(b+b)=a*b+a*b := by norm174
theorem center (a b s : Int) : (a+s)-(b+s)=a-b := by omega
theorem signedNoise (x y : Int) : x*(y-x)+x*x=x*y := by norm174
theorem distinct (a b : Int) (g : a=0) (h : b>0) : a≠b := by omega
-- Weighted independent-mode bound for arbitrary many directed couplings.
def totals (l : List (Int × Int × Int)) := (l.map (fun t => t.1+t.2.1)).sum
theorem fresh (l : List (Int × Int × Int))
 (h : ∀ t ∈ l, 0≤t.1 ∧ 0≤t.2.1 ∧ t.2.2*t.2.2 ≤ t.1*t.2.1) :
 ((l.map (fun t => t.2.2)).sum + (l.map (fun t => t.2.2)).sum) ≤ totals l := by
 induction l with
 | nil => simp [totals]
 | cons x l ih =>
    have g := h x (by simp)
    have j := ih (by intro t m; exact h t (by simp [m]))
    have s := amgm _ _ _ g.2.2
    have k : x.2.2+x.2.2 ≤ x.1+x.2.1 := by
     apply Classical.byContradiction
     intro r
     have t := Int.mul_pos (show 0<x.2.2+x.2.2-(x.1+x.2.1) by omega)
       (show 0<x.2.2+x.2.2+(x.1+x.2.1) by omega)
     rw [show (x.2.2+x.2.2-(x.1+x.2.1))*(x.2.2+x.2.2+(x.1+x.2.1))=
        x.2.2*x.2.2+x.2.2*x.2.2+x.2.2*x.2.2+x.2.2*x.2.2-
        (x.1+x.2.1)*(x.1+x.2.1) by norm174] at t
     omega
    unfold totals at *
    simp only [List.map_cons,List.sum_cons]
    omega
#print axioms positiveSum
#print axioms phaseChord
#print axioms noSlope
#print axioms signedFlux
#print axioms splitFlux
#print axioms phaseDispersion
#print axioms derivativeLoss
#print axioms phaseRepair
#print axioms assoc
#print axioms commute
#print axioms reciprocal
#print axioms phaseReverse
#print axioms pairPhase
#print axioms equalHistories
#print axioms twoWay
#print axioms noiseClosed
#print axioms squarePos
#print axioms loopCost
#print axioms residual
#print axioms linearV
#print axioms amgm
#print axioms reciprocalBound
#print axioms uncertainty
#print axioms partialTranspose
#print axioms vacuumBudget
#print axioms mixtureGain
#print axioms traceGap
#print axioms nullTT
#print axioms pureTrace
#print axioms tensorIdent
#print axioms traceInvolution
#print axioms nullWard
#print axioms waveSign
#print axioms RicciWeights
#print axioms shear
#print axioms commonGauge
#print axioms globalShift
#print axioms smearingVolume
#print axioms Higgs
#print axioms mixtureXi
#print axioms fourPass
#print axioms independentFlip
#print axioms flagMoment
#print axioms linkedPower
#print axioms doubleTime
#print axioms center
#print axioms signedNoise
#print axioms distinct
#print axioms fresh
end Response
