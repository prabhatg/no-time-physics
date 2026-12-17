import Std
namespace Visible
set_option maxHeartbeats 2000000
theorem bounded (a : Int) (lo : 6*a ≤ 2*a+3) (hi : 2*a+3 ≤ 6*(a+3)) :
    -3 ≤ a ∧ a ≤ 0 := by omega
theorem cancel (k q m : Int) (same : k + m = q + m) (old : k < 0) (new : 0 < q) :
    False := by omega
theorem trivial (n k : Nat) (inj : 9*n+k ≤ 9) (p : 0<k) : n=0 := by omega
theorem mirror (r k : Nat) (obs : r+k≥9) (bound : k≤4) :
    r≥5 ∧ 9<r+6 := by omega
theorem triplet (r k : Nat) (obs : r+k≥9) (bound : k≤1) : r≥8 := by omega
theorem noPair (r : Nat) (top : r+11≤11) : r=0 := by omega
theorem lineParity (a b : Int) : (a*b*(a+b))%2=0 := by
  rw [Int.mul_emod, Int.mul_emod a b, Int.add_emod]
  have h : a%2=0 ∨ a%2=1 := by omega
  have k : b%2=0 ∨ b%2=1 := by omega
  rcases h with h|h <;> rcases k with g|g <;> simp [h,g]
theorem cubeParity (u : Int) : (u*u*u)%2=u%2 := by
  rw [Int.mul_emod, Int.mul_emod u u]
  have : u%2=0 ∨ u%2=1 := by omega
  rcases this with h|h <;> simp [h]
theorem sumParity (a b c d : Int) (z : a+b+c+d=0) :
    (a*a*a+b*b*b+c*c*c+d*d*d)%2=0 := by
  have := cubeParity a
  have := cubeParity b
  have := cubeParity c
  have := cubeParity d
  omega
theorem threeImpossible (p q : Int) (h : p%2=0) (k : q%2=0) :
    p*q ≠ -18 ∧ p*q ≠ 18 := by
  have hp : p=2*(p/2) := by omega
  have hq : q=2*(q/2) := by omega
  have e : p*q=4*((p/2)*(q/2)) := by
    calc p*q = (2*(p/2))*(2*(q/2)) := by exact (congrArg (fun x => x*q) hp).trans (congrArg (fun y => (2*(p/2))*y) hq)
         _ = _ := by rw [Int.mul_assoc, ← Int.mul_assoc (p/2), Int.mul_comm (p/2) 2, Int.mul_assoc 2 (p/2), ← Int.mul_assoc, show (2:Int)*2=4 by decide]
  omega
theorem wall (a b i j k l : Int) (z : i+j+k+l=0) :
    let r := a*b*(a+b)*(i*i*i+j*j*j+k*k*k+l*l*l)
    r ≠ -18 ∧ r ≠ 18 :=
  threeImpossible _ _ (lineParity a b) (sumParity i j k l z)
theorem det : (129089*(-17390)-(-43394)*(-61374):Int)= -4908121066 := by decide +kernel
theorem block (x y : Int) (u : 129089*x-43394*y=0) (v : -61374*x-17390*y=0) :
    x=0 ∧ y=0 := by omega
theorem conormal {K : Type} [Zero K] (R : K → K → K)
    (sep : ∀ a, (∀ b, R a b=0) → a=0) (x : K) (nz : x≠0)
    (flat : ∀ b, R x b=0) : False := nz (sep x flat)
theorem factorLift {P F : Type} (multiply : F → P) (obs : P → Prop)
    (lifts : ∀ p, ∃ f, multiply f=p) (triv : ∀ f, obs (multiply f)) :
    ∀ p, obs p := by
  intro p
  obtain ⟨f,rfl⟩ := lifts p
  exact triv f
theorem drift (t : Int) : -t*t+t*t=0 := by rw [Int.neg_mul]; omega
theorem moves (t : Int) (n : t≠0) : -t*t≠0 := by
  rw [Int.neg_mul]
  have := Int.mul_ne_zero n n; omega
theorem factors (i j k : Nat) (a : i≥2 ∨ j≥2)
    (b : i≥2 ∨ k≥2) (c : j≥2 ∨ k≥2) : 4≤i+j+k := by omega
theorem fullCost (n : Nat) (lo : 5≤n) : 24≤4*n+4 := by omega
theorem massless (n : Nat) (p : n+13=7*4+1) : n=16 := by omega
theorem exponent : 12*2+3-1=26 := by decide +kernel
theorem nonzeroDet (t : Int) (n : t≠0) : (-6757:Int)*t^26 ≠ 0 := by
  apply Int.mul_ne_zero (by decide)
  have h : ∀ m : Nat, t^m ≠ 0 := by
    intro m
    induction m with
    | zero => rw [Int.pow_zero]; decide
    | succ m ih => rw [Int.pow_succ]; exact Int.mul_ne_zero ih n
  exact h 26
theorem recurrence (p q n : Nat) (a : n=12*p+q-1) (b : p=2) (c : q=3) :
    n=26 := by omega
theorem transported (e t : Int) (h : e=t*t) : -e+t*t=0 := by omega
theorem net (a b c d : Nat) (x : a+b+c+d=8) (y : a=1) (z : b=3)
    (w : c=3) : d=1 := by omega
theorem regular (r k : Nat) (u : r=9) (d : r+k=10) : k=1 := by omega
theorem count : 126*37+9*37+8*9*37=7659 := by decide +kernel
theorem maxFailure (hi lo : Int) (ord : lo≤hi) (sub : hi<0) (quot : 0<lo) :
    False := by omega
theorem sharpCost (s f : Int) (budget : f-s≤8) (odd : 2≤s)
    (slope : 1323*s ≤ 4*f) : False := by omega
theorem ratio : 33*4-126=6 ∧ 31*4+2=126 ∧ 6^2+3*2^2=48 ∧ 126^2=12*1323 :=
  by decide +kernel
#print axioms bounded
#print axioms cancel
#print axioms trivial
#print axioms mirror
#print axioms triplet
#print axioms noPair
#print axioms lineParity
#print axioms cubeParity
#print axioms sumParity
#print axioms threeImpossible
#print axioms wall
#print axioms det
#print axioms block
#print axioms conormal
#print axioms factorLift
#print axioms drift
#print axioms moves
#print axioms factors
#print axioms fullCost
#print axioms massless
#print axioms exponent
#print axioms nonzeroDet
#print axioms recurrence
#print axioms transported
#print axioms net
#print axioms regular
#print axioms count
#print axioms maxFailure
#print axioms sharpCost
#print axioms ratio
end Visible
