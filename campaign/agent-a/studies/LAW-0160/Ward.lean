import Std
namespace Selection
set_option maxHeartbeats 4000000

def idx (a : Int) : Int := max a 0 - max (-a) 0
theorem signed (a : Int) : idx a = a := by unfold idx; omega
theorem minimal (d : Int) : idx (-d)+idx (-2*d)-idx (-3*d-1)=1 := by
  simp only [signed]; omega
theorem six (a b : Int) :
    3*idx (a+1)+3*idx (b+1)-3*idx a-3*idx b+4*idx (-a-b)-4*idx (-a-b)=6 := by
  simp only [signed]; omega
theorem fixedE (s h : Int) (e : s+2=0) (c : 3-2*(s+h)=3) : s= -2 ∧ h=2 := by omega
theorem noWeight (u v w y : Nat) : 6+2*u+4*v+4*w+6*y ≠ 0 := by omega
theorem onlyPole (d k : Int) (h : idx (-d)+idx (-2*d)-idx (-3*d-1)+k=0) :
    k= -1 := by rw [minimal] at h; omega
theorem coeffZero {K : Type} [Zero K] (a : Nat → K)
    (ward : ∀ j, a j ≠ 0 → (1:Int)+j=0) : a = fun _ => 0 := by
  funext i
  apply Classical.byContradiction
  intro h
  have := ward i h
  omega
theorem pNoSection (a b : Int) (h : 0≤a) (k : 0≤b) :
    -1-a-b<0 ∧ -1-2*(a+b)<0 := by omega
theorem ray (x y s : Int) (h : x≥0) (k : y≥0) (m : s≥0)
    (a : x+4*s=0) (b : y+4*s=0) : x=0 ∧ y=0 ∧ s=0 := by omega
theorem expectedDim (a b : Int) : 3*a+2+3*b+2-(3*(a+b)+1)=3 := by omega
theorem detLine (e d : Int) : (5*d-3*e)+4*d=3*(3*d+1)-3*(e+1) := by omega
theorem visibleOnly (e d : Int) (p : d>0) : 5*d-3*e≠3*(3*d+1)-3*(e+1) := by omega
theorem positive (a b : Nat) (p : a+b>0) : 0<a ∨ 0<b := by omega
theorem derivative {K : Type} [Zero K] [Mul K]
    (nodiv : ∀ x y : K, x*y=0 → x=0 ∨ y=0) (c h : K) (nz : h≠0)
    (silent : h*c=0) : c=0 := (nodiv h c silent).resolve_left nz
theorem missingBoundary (v h k e : Int) (a : v=1) (b : h=2)
    (c : k= -1) (d : e=6) : v+h-(k+e)= -2 := by omega
theorem cubicChart (t v : Int) (a : t=3) (b : v=3) : t+v=6 := by omega
theorem corrected (x y u v : Int) (agree : x-6*u=y-6*v) (nz : u≠v) :
    x≠y ∧ x-3*u≠y-3*v := by omega
theorem split {A : Type} [Zero A] [Add A] (graph base : A)
    (z : ∀ x : A, x+0=x) (h : graph+base=0) (g : graph≠0) : base≠0 := by
  intro b
  rw [b,z] at h
  exact g h
theorem bezout {K : Type} [Zero K] [Mul K] [Add K] [OfNat K 1]
    (m : ∀ x : K, x*0=0) (a : (0:K)+0=0) (n : (1:K)≠0)
    (u v D d : K) (w : u*D+v*d=1) (h : D=0) : d≠0 := by
  intro t
  rw [h,t,m,m,a] at w
  exact n w.symm
theorem paired (x y : Int) (a : 79*x+323*y=0) (b : 53*x+391*y=0) :
    x=0 ∧ y=0 := by omega
theorem varyingExtension (a t : Int) : -(a*t)+t*a=0 := by
  rw [Int.mul_comm t a]; omega
theorem quotient (t : Int) (d : 2*t%3=0) : t%3=0 := by omega
theorem obstruction (a b c : Int) (D : a+b+c=0) (x : 0≤a) (y : 0≤b) (z : 0≤c) :
    a=0 ∧ b=0 ∧ c=0 := by omega
#print axioms signed
#print axioms minimal
#print axioms six
#print axioms fixedE
#print axioms noWeight
#print axioms onlyPole
#print axioms coeffZero
#print axioms pNoSection
#print axioms ray
#print axioms expectedDim
#print axioms detLine
#print axioms visibleOnly
#print axioms positive
#print axioms derivative
#print axioms missingBoundary
#print axioms cubicChart
#print axioms corrected
#print axioms split
#print axioms bezout
#print axioms paired
#print axioms varyingExtension
#print axioms quotient
#print axioms obstruction
end Selection
