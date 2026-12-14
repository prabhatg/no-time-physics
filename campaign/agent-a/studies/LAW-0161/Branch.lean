import Std
namespace Hidden
set_option maxHeartbeats 4000000
theorem dimension (h r : Int) (rank : r=0 ∨ r=1)
    (size : h=(12-7-3)+(4-3-r)) : h=2 ∨ h=3 := by omega
theorem transverse (h : Nat) (lo : 2≤h) (hi : h≤3) : h-2≤1 := by omega
theorem mainFamily (h : Nat) (s : h=2 ∨ h=3) :
    10+11+h=23 ∨ 10+11+h=24 := by omega
theorem packedBound : 12*5*3*24^4*4^4 < 2^63 := by decide +kernel
theorem powers (n j : Nat) (p : 0<n) (b : 3≤j) : 2*n<j*n := by
  have := Nat.mul_le_mul_right n b
  omega
theorem step (n c : Nat) (p : 0<c) : 2*n<2*n+c := by omega
theorem force {K : Type} [Zero K] [Mul K] (a b : K)
    (nz : ∀ x y : K, x*y=0 → x=0 ∨ y=0) (h : a≠0) (z : a*(b*b)=0) : b=0 := by
  have r := (nz _ _ z).resolve_left h
  exact (nz _ _ r).elim id id
theorem noPole {R : Type} [Zero R] [Mul R] (b : R)
    (dom : ∀ x y : R, x*y=0 → x=0 ∨ y=0) (eq : b*b=0) : b=0 := by
  exact (dom _ _ eq).elim id id
theorem divide {R : Type} [Zero R] [Mul R] (vanish : R → Prop)
    (prime : ∀ a b, vanish (a*b) → vanish a ∨ vanish b)
    (b : R) (eq : vanish (b*b)) : vanish b := (prime _ _ eq).elim id id
theorem shift (u b c : Int) (eq : b=u*c) : b + u*(-c)=0 := by
  rw [eq, Int.mul_neg]; omega
theorem arbitraryOrder (cleared : Nat → Prop) (base : cleared 0)
    (advance : ∀ n, cleared n → cleared (n+1)) : ∀ n, cleared n := by
  intro n
  induction n with
  | zero => exact base
  | succ j ih => exact advance j ih
theorem unique {K : Type} [Zero K] [Mul K] (x y : K)
    (z : K → K → K) (sub : ∀ a b, z a b=0 → a=b)
    (U : K) (nz : ∀ a b : K, a*b=0 → a=0 ∨ b=0)
    (u : U≠0) (g : U*(z x y*z x y)=0) : x=y :=
  sub x y (force U (z x y) nz u g)
theorem incidence (a b : Nat) (x : a>0) (y : b>0) (z : 2*b≤a) :
    a+b≥3 ∧ (a+b=3 → a=2 ∧ b=1) := by omega
theorem slope : 45*(-1:Int)+21*2= -3 := by decide +kernel
theorem count : 142884=9*15876 ∧ 285768=2*142884 := by decide +kernel
theorem transverseMinor :
    ((9*(6*6-0*11)-12*(11*6-0*11)+12*(11*11-6*11):Int)%13)=10 := by decide +kernel
theorem slice : ((4*11-9*7:Int)%13)=7 := by decide +kernel
theorem pair (x y : Int) (a : 12*x+12*y=0) (b : 6*x=0) : x=0 ∧ y=0 := by omega
theorem minimalSlope (a b : Int) (p : a+b>0) (q : 2*b≤a) : a>0 := by omega
theorem simple (x : Int) (h : x≠0) : 2*x≠0 := by omega
theorem rank (s : Nat) (p : s≤1) : s<2 := by omega
#print axioms dimension
#print axioms transverse
#print axioms mainFamily
#print axioms packedBound
#print axioms powers
#print axioms step
#print axioms force
#print axioms noPole
#print axioms divide
#print axioms shift
#print axioms arbitraryOrder
#print axioms unique
#print axioms incidence
#print axioms slope
#print axioms count
#print axioms transverseMinor
#print axioms slice
#print axioms pair
#print axioms minimalSlope
#print axioms simple
#print axioms rank
end Hidden
