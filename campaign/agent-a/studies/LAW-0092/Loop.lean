import Std
namespace Loop
-- The leading principal determinants of 99 I - 50 times adjacency.
def pivots : Nat → Int × Int
  | 0 => (1,99)
  | n+1 => let z := pivots n; (z.2,99*z.2-2500*z.1)
theorem det20 : (pivots 20).2=93701722110804700898737844039202099 := by decide
theorem det21 : (pivots 21).2= -19194460427111682238948645261620244699 := by decide
theorem positive : ((List.range 21).all fun i => decide ((pivots i).2>0))=true := by decide
def witness : List Nat :=
 [1362,2698,3984,5196,6311,7308,8170,8879,9423,9791,9977,9977,9791,9423,8879,8170,7308,6311,5196,3984,2698,1362]
def cross (xs : List Nat) := (List.zipWith Nat.mul xs xs.tail).sum
def normsq (xs : List Nat) := (xs.map fun x => x*x).sum
theorem witnessN : witness.length=22 := by decide
theorem witnessValue : cross witness=1139334775 ∧ normsq witness=1150046370 := by decide
theorem exceeds : 99*normsq witness < 100*cross witness := by decide
-- Idle phases depend on conserved totals when waiting is common.
theorem arms (n a b x y : Int) (h : a+b+x+y=n) :
    8*(a+x)+8*(b+y)=8*n := by omega
theorem charge (k a x : Int) (h : a+x=k) : (a+1)+(x-1)=k := by omega
theorem shifted (d f w : Int) : f+(w+d-f)=w+d := by omega
theorem noRefusal (d0 d f w : Int)
    (a : 0≤d0 ∧ d0≤1) (b : 0≤f ∧ f≤1) (h : d+w=1+d0) :
    0≤w+d-f ∧ w+d-f≤2 := by omega
theorem levelMinimum (k top : Int)
    (a : 0≤k-1) (b : k+1≤top) : 2≤top := by omega
theorem telescopes (now next start d : Int) (h : now+d=start) :
    (now+d-next)+next=start := by omega
theorem impossible (d b : Int) (a : 0≤d ∧ d≤1) (h : b+d=2)
    (s : b≤1) : d=1 := by omega
theorem smallFails : ¬ (0 ≤ (1:Int)+1-0 ∧ (1:Int)+1-0≤1) := by decide
theorem demand (x y : Int) (a : 0≤x ∧ x≤2) (b : 0≤y ∧ y≤2) :
    -2 ≤ x-y ∧ x-y ≤ 2 := by omega
theorem erase (x y : Bool) : ((x ^^ y) ^^ y)=x := by
  revert x y; decide
theorem history (x y z : Bool) :
    ((x ^^ y)=(x ^^ z)) ↔ y=z := by
  revert x y z; decide
theorem relativeBit (x q : Nat) : (x+2*q)%2 = x%2 := by omega
theorem localSign (x y z : Bool) :
    ((x ^^ z) ^^ (y ^^ z)) = (x ^^ y) := by
  revert x y z; decide
theorem firstPilot : (1:Int)*(-1) ≠ 1 := by decide
theorem ambiguity {α : Type} (f : α → Int) (u v : α) (a b : Int)
    (h : u=v) (sep : a-b>20000) (left : a-f u≤10000) : f v-b>10000 := by
  rw [h] at left
  omega
theorem passFour (a b : Int) (ha : a≤ -413156) (hb : b≥2003) : b-a>20000 := by omega
theorem finite (wanted good size : Nat) (h : wanted*good≤size*100) (k : good≥99)
    (q : wanted=8) : size≥8 := by subst wanted; omega
end Loop
