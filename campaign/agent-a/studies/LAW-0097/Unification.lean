import Std
namespace Geometry

-- Triangle inequality reduction. Units are 0.001 electron masses.
-- k = |n|. The vector triangle step bounds deviations by (k+1) electron masses.
theorem noTower (k : Nat) (m : Int)
    (lower : 206768 * (k:Int) - 1000*((k:Int)+1) ≤ m)
    (upper : m ≤ 206769 * (k:Int) + 1000*((k:Int)+1)) :
    m < 3476540 ∨ m > 3477920 := by
  by_cases h : k ≤ 16 <;> omega

-- Force coefficient normalized to the Newton term.
theorem same : (4 : Int) - 3 - 1 = 0 := by decide
theorem opposite : (-4 : Int) - 3 - 1 = -8 := by decide

-- Exact identity for squared mass and squared charge with a common denominator.
theorem towerBound (mom2 bulk2 q2 mass2 : Int) (hb : 0 ≤ bulk2)
    (hq : q2 = 4*mom2) (hm : mass2 = bulk2 + mom2) :
    q2 ≤ 4*mass2 := by omega
theorem saturates (mom2 bulk2 q2 mass2 : Int)
    (hq : q2 = 4*mom2) (hm : mass2 = bulk2 + mom2)
    (sat : q2 = 4*mass2) : bulk2=0 := by omega

-- Use squared values measured in millionths of the spectral span squared.
-- T and U are squared link amplitudes. E and H are squared diagonal entries.
theorem hierarchy (E H T U trace2 : Int)
    (e : E ≤ 8836) (h : H ≤ 360000) (v : 2*T ≤ 38000)
    (tr : trace2 ≥ 1000000)
    (shape : trace2 = E+2*H+4*T+2*U) :
    U > 4*T := by omega

theorem additiveFails (t u : Int) (pos : 0 ≤ t) (need : u > 4*t) :
    u ≠ t := by omega

-- For identical mu and tau norms in the third column.
theorem equalRows (e m t one : Int) (n : e+m+t=one) (r : m=t) :
    2*m=one-e := by omega

-- Discrete gauge change preserves time-ordered products by telescoping.
theorem intertwine {V : Type} (a b w : Nat → V → V) (f g : Nat → V)
    (start : g 0=w 0 (f 0)) (fa : ∀ i, f (i+1)=a i (f i))
    (gb : ∀ i, g (i+1)=b i (g i))
    (link : ∀ i x, b i (w i x)=w (i+1) (a i x)) :
    ∀ i, g i=w i (f i) := by
  intro i
  induction i with
  | zero => exact start
  | succ i ih => rw [gb,ih,link,fa]

-- Lists of transfer matrices, transpose is an anti-homomorphism.
def product {V : Type} (mul : V → V → V) (one : V) : List V → V
  | [] => one
  | x :: xs => mul x (product mul one xs)
theorem append {V : Type} (mul : V → V → V) (one : V)
    (left : ∀ x, mul one x=x) (assoc : ∀ x y z, mul (mul x y) z=mul x (mul y z))
    (xs ys : List V) : product mul one (xs++ys)=mul (product mul one xs) (product mul one ys) := by
  induction xs with
  | nil => simp [product,left]
  | cons x xs ih => simp only [List.cons_append,product,ih,assoc]
theorem reversed {V : Type} (mul : V → V → V) (one : V) (tr : V → V)
    (left : ∀ x, mul one x=x) (right : ∀ x, mul x one=x)
    (assoc : ∀ x y z, mul (mul x y) z=mul x (mul y z))
    (unit : tr one=one) (anti : ∀ x y, tr (mul x y)=mul (tr y) (tr x))
    (xs : List V) :
    tr (product mul one xs) = product mul one (xs.reverse.map tr) := by
  induction xs with
  | nil => simp [product,unit]
  | cons x xs ih =>
    rw [product,anti,ih,List.reverse_cons,List.map_append,append mul one left assoc]
    simp [product,right]

theorem sumAppend (a b : List Int) : (a++b).sum = a.sum+b.sum := by
  induction a with
  | nil => simp
  | cons x xs ih => simp [ih,Int.add_assoc]

theorem conservation (m : Nat → Int) (flux : Nat → Int)
    (step : ∀ i, m (i+1)-m i=flux i)
    (n : Nat) : m n - m 0 = ((List.range n).map flux).sum := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ,List.map_append,sumAppend]
    have h := step n
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
    omega
end Geometry
#print axioms Geometry.noTower
#print axioms Geometry.same
#print axioms Geometry.opposite
#print axioms Geometry.towerBound
#print axioms Geometry.saturates
#print axioms Geometry.hierarchy
#print axioms Geometry.additiveFails
#print axioms Geometry.equalRows
#print axioms Geometry.intertwine
#print axioms Geometry.append
#print axioms Geometry.reversed
#print axioms Geometry.conservation
#print axioms Geometry.sumAppend

-- At x=1 with V=a x+b x^2+c x^3. Include a separate response for shape.
theorem Geometry.balance (a b c : Int)
    (flat : a+b+c=0) (ext : a+2*b+3*c=0) :
    a=c ∧ b= -2*c ∧ 2*b+6*c=2*c := by omega
theorem Geometry.torus (a c : Int) (flux : c>0) (flat : a+c=0) :
    a+3*c ≠ 0 := by omega
#print axioms Geometry.balance
#print axioms Geometry.torus
