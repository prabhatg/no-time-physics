import Std
namespace Wilson
set_option maxHeartbeats 4000000

-- Cyclic projection, index and kinetic-independent rank counts
theorem kernel (a b c : Int) (x : (a-b)%3=0) (y : (b-c)%3=0) :
    a%3=b%3 ∧ b%3=c%3 := by omega
theorem equalPhases (a b c : Int) (x : (a+b+c)%3=0) :
    (a-b)%3=(b-c)%3 ∧ (b-c)%3=(c-a)%3 := by omega
theorem colorPhase : (1-0:Int)%3=1 ∧ (0-1:Int)%3=2 := by decide
theorem projection (i j n : Int) (p : i+2*j=14) (q : i-j=2)
    (k : 3*n=23-14) : i=6 ∧ j=4 ∧ n=3 := by omega
theorem indexTrace (u v w : Int) (p : u+v+w=9) (q : u=v) (r : v=w) :
    u=3 ∧ v=3 ∧ w=3 := by omega
theorem monadBound (r h : Int) (e : r+2≤32) (l : h≥53-r) : h≥23 := by omega
theorem factorBound (r s : Nat) (h : r≤s) (u : s≤4) : r<6 := by omega
theorem determinantBlock (a b c : Int) :
    a*(b*c)+a*(c*b)=2*(a*(b*c)) := by rw [Int.mul_comm c b];omega
theorem incidence (x y z : Int) (a : x+y=0) (b : x+z=0) (c : y+z=0) :
    x=0 ∧ y=0 ∧ z=0 := by omega
theorem regular (t u : Int) (a : t+2*u=30) (b : t-u=0) : t=10 ∧ u=10 := by omega
theorem invariantKernel (t u : Int) (a : t+2*u=10) (b : t-u=1) :
    t=4 ∧ u=3 := by omega
theorem localDimension (e f g : Int) (h : e=2*10+2*2) (j : f=2*4)
    (k : g=e-f) : g=16 ∧ g≠20 := by omega
theorem allDirections (a b n : Nat) (u : a=12) (v : b=4)
    (l : a+b≤n) (h : n≤16) : n=16 := by omega
theorem baseline (v w t : Int) (a : v-w=3) : (v-t)-(w-t)=3 := by omega
theorem surviving (l q h : Nat) (a : l≤2) (b : q=0) (c : h=0) :
    6-l≥4 ∧ 4-q=4 ∧ 4-h=4 ∧ 6-l+(4-q)+(4-h)≥12 := by omega
theorem extension (n k m : Int) (p : n+k=23) (r : m+k=14) (t : k≤2) :
    n≥21 ∧ m≥12 ∧ n-m=9 := by omega
theorem fullRankTest (l q h : Nat) (a : l≤6) (b : q≤4) (c : h≤4) :
    (6-l+(4-q)+(4-h)=0) ↔ (l=6 ∧ q=4 ∧ h=4) := by omega
theorem axial (x y : Int) (a : -8*x+4*y=0) (b : 4*x-8*y=0) :
    x=0 ∧ y=0 := by omega
theorem nonzeroRows (a b c d : Int)
    (p : a*c=0) (q : a*d=0) (r : b*c=0) (s : b*d=0) :
    (a=0 ∧ b=0) ∨ (c=0 ∧ d=0) := by
  by_cases h : a=0
  · by_cases k : b=0
    · exact Or.inl ⟨h,k⟩
    · exact Or.inr ⟨(Int.mul_eq_zero.mp r).resolve_left k,(Int.mul_eq_zero.mp s).resolve_left k⟩
  · exact Or.inr ⟨(Int.mul_eq_zero.mp p).resolve_left h,(Int.mul_eq_zero.mp q).resolve_left h⟩

#print axioms kernel
#print axioms equalPhases
#print axioms colorPhase
#print axioms projection
#print axioms indexTrace
#print axioms monadBound
#print axioms factorBound
#print axioms determinantBlock
#print axioms incidence
#print axioms regular
#print axioms invariantKernel
#print axioms localDimension
#print axioms allDirections
#print axioms baseline
#print axioms surviving
#print axioms extension
#print axioms fullRankTest
#print axioms axial
#print axioms nonzeroRows
end Wilson
