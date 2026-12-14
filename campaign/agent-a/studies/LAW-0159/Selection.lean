import Std
namespace Instanton
set_option maxHeartbeats 2000000

theorem pureInvisible {I A V : Type} (sum : (I → V) → A)
    (one : I → Int → V) (h : ∀ i t, one i t = one i 0) (s : Int) :
    sum (fun i => one i s) = sum (fun i => one i 0) := by
  exact congrArg sum (funext fun i => h i s)

theorem flatFamily {P : Type} (point : Int → P) (critical target : P → Prop)
    (symm : ∀ s, critical (point 0) → critical (point s))
    (start : critical (point 0)) (shift : ¬ target (point 1)) :
    ¬ (∀ x, critical x → target x) := by
  intro h
  exact shift (h _ (symm 1 start))

theorem jump (c d s : Int) : (c+s)-d=(c-d)+s := by omega
theorem rowGauge (c d s : Int) : (c+s)-(d+s)=c-d := by omega
theorem weak (s : Int) :
  -167660775508*s-770160537941*s+337030739589*s= -600790573860*s := by omega
theorem exitsBoth (s : Int) (h : s ≠ 0) :
    s ≠ 0 ∧ -600790573860*s ≠ 0 := by omega
theorem independent (s t : Int) (hd : s=0)
    (hw : -600790573860*s-770160537941*t=0) : s=0 ∧ t=0 := by omega
theorem bounds (i j : Int) (sm : i+j≥0) (a : i≤2) (b : j≤2) :
    -2≤i ∧ -2≤j ∧ -4-i<0 ∧ -4-j<0 := by omega
theorem counts : 21*3^2=189 ∧ 189/9=21 ∧ 189*9=1701 ∧ 8262/9=918 := by decide +kernel
theorem ranks (n : Nat) (dim : 7+n=21) : n=14 ∧ n-10=4 := by omega
theorem twist (a b c : Int) :
   (6*a+6*b+4*c)-(4*a+4*b) = 2*(a+b+2*c) := by omega
theorem shearBoundary (a b c : Int) :
    6*a+6*b+5*c-(a+b+2*c)=5*a+5*b+3*c := by omega
theorem hiddenChern (x y z : Int) :
   (x+5*y+z)+2*(x+2*y+z)=3*x+9*y+3*z := by omega
theorem anomalyOverCurve (a b : Int) : a+5*b+2*a+4*b=3*a+9*b := by omega

theorem shearInvariant {B C K : Type} (det : (B → C) → K)
    (S : C → C) (inv : ∀ A, det (S ∘ A) = det A)
    (A A' : B → C) (col : ∀ v, A' v = S (A v)) : det A' = det A := by
  have e : A' = S ∘ A := funext col
  rw [e, inv]

theorem neededForStationarity {K : Type} [Zero K] (F : K → K) (L : K)
    (atZero : F 0 = L) (nz : L ≠ 0) : F 0 ≠ 0 := by
  rw [atZero]
  exact nz

theorem tunedCurvature {K : Type} [Zero K] [Mul K] [Add K] [OfNat K 1]
    (mul0 : ∀ a : K, a*0=0) (add0 : (0:K)+0=0) (nz : (1:K)≠0)
    (L Q U V : K) (bezout : U*L+V*Q=1) (root : L=0) : Q≠0 := by
  intro h
  rw [root,h,mul0,mul0,add0] at bezout
  exact nz bezout.symm

theorem flatRival (s : Int) : 2*s+(-2*s)=0 ∧ s+(-2*s)/2=0 := by omega
theorem isolatedRival (s t : Int) (h : 2*s+t=0) (g : s=0) : s=0 ∧ t=0 := by omega
theorem signSwap (a b : Int) : -(a-b)=b-a := by omega
theorem measure (a b : Int) : 3*(a+1)+3*(b+1)-3*(a+b)=6 := by omega
theorem obstruction (e j h : Nat) : 6+e+3*j+6*h ≠ 0 := by omega
theorem spectator (m : Int) (cancel : 3-3-4+m=0) : m=4 := by omega
#print axioms pureInvisible
#print axioms flatFamily
#print axioms jump
#print axioms rowGauge
#print axioms weak
#print axioms exitsBoth
#print axioms independent
#print axioms bounds
#print axioms counts
#print axioms ranks
#print axioms twist
#print axioms shearBoundary
#print axioms hiddenChern
#print axioms anomalyOverCurve
#print axioms shearInvariant
#print axioms neededForStationarity
#print axioms tunedCurvature
#print axioms flatRival
#print axioms isolatedRival
#print axioms signSwap
#print axioms measure
#print axioms obstruction
#print axioms spectator
end Instanton
