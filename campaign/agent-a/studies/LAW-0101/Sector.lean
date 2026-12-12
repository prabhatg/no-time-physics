import Std
namespace Volume

-- Integer increments or common-unit charges. An edge denotes an accessible matrix element.
inductive Reach {A : Type} (edge : A → A → Prop) (i : A) : A → Prop where
  | self : Reach edge i i
  | extend {j k : A} : Reach edge i j → edge j k → Reach edge i k

theorem edgeShift (x y d : Int) (nonzero : d ≠ 0) :
    d*x-d*y=0 ↔ x=y := by
  constructor
  · intro h
    have eq : d*(x-y)=0 := by rw [Int.mul_sub];omega
    rcases Int.mul_eq_zero.mp eq with z|z
    · exact False.elim (nonzero z)
    · omega
  · intro h; rw [h];omega

theorem accessible {A : Type} (edge : A → A → Prop) (v : A → Int)
    (vanish : ∀ i j, edge i j → ∀ d : Int, d*v i-d*v j=0)
    (i j : A) (path : Reach edge i j) : v i=v j := by
  induction path with
  | self => rfl
  | extend _ e ih =>
    exact ih.trans ((edgeShift _ _ 1 (by decide)).mp (vanish _ _ e 1))

theorem fullAccess {A : Type} (v : A → Int)
    (all : ∀ i j : A, ∀ d : Int, d*v i-d*v j=0) : ∀ i j, v i=v j := by
  intro i j;exact (edgeShift _ _ 1 (by decide)).mp (all i j 1)

theorem internal (x y n m d : Int) (fixed : x+n=y+m) :
    d*(x-y)+d*(n-m)=0 := by
  rw [← Int.mul_add]
  have h : x-y+(n-m)=0 := by omega
  rw [h,Int.mul_zero]

theorem exchange (n m a : Int) : (n+a)+(m-a)=n+m ∧ (n+a)-(m-a)=n-m+2*a := by omega

theorem rotor (p n m t d : Int) :
    (p*n+t+d=p*m+t) ↔ d=p*(m-n) := by
  rw [Int.mul_sub]; omega

theorem endpoint (q r x y : Int) (e : r=q+x) :
    (r+y)-(q+y)=x := by omega

theorem momentumShift (p e d : Int) : (p-d)+(e+d)=p+e := by omega

theorem twoReadings (a b v k : Int) (base : a=b+k*v) : a-b=k*v := by omega

theorem derivativeShift (j j' x v : Int)
    (fixed : j' - 2*x*v = j) : j'-j=2*x*v := by omega

theorem distinctSlope (x y v : Int) (nz : v ≠ 0) (unequal : x ≠ y) :
    x*v ≠ y*v := by
  intro eq
  have m : (x-y)*v=0 := by rw [Int.sub_mul]; omega
  rcases Int.mul_eq_zero.mp m with h|h
  · exact unequal (by omega)
  · exact nz h

theorem twoMoments (x y z x' y' z' : Int)
    (v : x+y+z=x'+y'+z') (f : x+2*y+3*z=x'+2*y'+3*z') :
    x-x'=z-z' ∧ y-y'= -2*(z-z') := by omega

theorem threeMoments (x y z x' y' z' : Int)
    (v : x+y+z=x'+y'+z') (f : x+2*y+3*z=x'+2*y'+3*z')
    (s : x+4*y+9*z=x'+4*y'+9*z') : x=x' ∧ y=y' ∧ z=z' := by omega

theorem compensation (a a' b b' : Int) (fix : a+b=a'+b') :
    b'-b= -(a'-a) := by omega

theorem covariance (x y v w : Int) (same : x+y=v) : w*x+w*y=w*v := by
  rw [← Int.mul_add,same]

theorem gauss (incoming outgoing next left right : Int)
    (a : outgoing-incoming=left) (b : next-outgoing=right) :
    (outgoing-1)-incoming=left-1 ∧ next-(outgoing-1)=right+1 := by omega

theorem compactAlias (period n q w : Int) (h : q=period*n+w) :
    q-w=period*n := by omega

theorem commonClock (e f a b : Int) (align : a-b=e-f) (d : Int) :
    (a+d)-(b+d)=e-f := by omega
end Volume
#print axioms Volume.edgeShift
#print axioms Volume.accessible
#print axioms Volume.fullAccess
#print axioms Volume.internal
#print axioms Volume.exchange
#print axioms Volume.rotor
#print axioms Volume.endpoint
#print axioms Volume.momentumShift
#print axioms Volume.twoReadings
#print axioms Volume.derivativeShift
#print axioms Volume.distinctSlope
#print axioms Volume.twoMoments
#print axioms Volume.threeMoments
#print axioms Volume.compensation
#print axioms Volume.covariance
#print axioms Volume.gauss
#print axioms Volume.compactAlias
#print axioms Volume.commonClock
