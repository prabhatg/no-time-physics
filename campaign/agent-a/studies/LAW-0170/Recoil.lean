import Std
namespace Recoil
set_option maxHeartbeats 4000000
macro "norm170" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Integer and cleared rational statements, no continuous spectral assumptions encoded.
theorem grouped (x y z : Int) :
 (x+y+z)*(x+y+z)+x*x+y*y+z*z=
 (x+y)*(x+y)+(x+z)*(x+z)+(y+z)*(y+z) := by norm170
theorem pairCov (x y a b : Int) :
 a*(x+y)+b*(x+y)*(x+y)-(a*x+b*x*x)-(a*y+b*y*y)=b*x*y+b*x*y := by norm170
theorem addCross (x y z b : Int) : b*(x+y)*z=b*x*z+b*y*z := by norm170
theorem bilinearNat (g : Nat → Nat → Int)
 (h : ∀ i j k, g (i+j) k=g i k+g j k)
 (j : ∀ i k l, g i (k+l)=g i k+g i l) (x y : Nat) :
 g x y=(x:Int)*(y:Int)*g 1 1 := by
 have one : ∀ n : Nat, g 1 n=(n:Int)*g 1 1 := by
  intro n
  induction n with
  | zero =>
   have t:=j 1 0 0
   simp only [Nat.zero_add] at t
   change g 1 0 = (0:Int)*g 1 1
   rw [Int.zero_mul];omega
  | succ n ih => rw [j,ih];simp [Int.add_mul]
 induction x with
 | zero =>
  have t:=h 0 0 y
  simp only [Nat.zero_add] at t
  change g 0 y = (0:Int)*y*g 1 1
  rw [Int.zero_mul,Int.zero_mul];omega
 | succ n ih => rw [h,ih,one y];simp [Int.add_mul]
theorem massLaw (f : Nat → Int) (a b : Int) (zero : f 0=0)
 (step : ∀ n : Nat, f (n+1)=f n+a+b+b*n+b*n) (m : Nat) :
 f m=a*m+b*m*m := by
 induction m with
 | zero => change f 0=a*0+b*0*0; simp [zero]
 | succ n ih =>
  rw [step,ih]
  simp only [Int.natCast_add,Int.natCast_one]
  norm170
theorem cap (n b a : Int) : a*n+b*n*n=n*(a+n*b) := by norm170
theorem boundary (x y z : Int) : (y-x)+(z-y)=z-x := by omega
theorem recoil (f g m : Int) (h : m=f+g) : (m-f)-g=0 := by omega
theorem ward (s q t k : Int) (p : 0<t) (a : 9*s*s*k*t≥q*q*q*q*t*t) :
 q*q*q*q*t ≤ 9*s*s*k := by
 exact Int.le_of_mul_le_mul_right a p
theorem shell (l h t u : Int) (low : l ≤ 6*t) (high : h ≥ u)
 (tr : t ≤ 9*u) : l ≤ 54*h := by omega
theorem weightedShell (a b s q : Int) (h : a ≤ 54*b) (p : 0 ≤ q) (m : q*a=s) :
 s ≤ q*(54*b) := by rw [← m];exact Int.mul_le_mul_of_nonneg_left h p
theorem metric (x y z : Int) (a : x ≤ 54*y) (b : y ≤ 64*z) : x ≤ 3456*z := by omega
theorem trace (x r p : Int) (h : 3*p=r-4*x) : 3*p-r= -4*x := by omega
theorem radiation (r x p : Int) (h : 3*p=r-4*x) : 3*(p+x)=r-x := by omega
theorem expansion (r x p : Int) (h : 3*p=r-4*x) : -(r+3*p)=2*(2*x-r) := by omega
theorem energy (d r x p : Int) (h : 3*p=r-4*x) (g : d+3*(r+p)=0) :
 d=4*(x-r) := by omega
theorem tide (a b r : Int) (h : a=b) :
 (4*a-4*b+r)=r := by omega
theorem filteredVar (x y z : Int) (h : y=z) : 4*x-4*y+z=4*x-3*y := by omega
theorem gram (x y : Int) : (x-y)*(x-y)+x*y+x*y=x*x+y*y := by norm170
theorem riccati (d h x : Int) (r : d=2*(1+x-h*h)) : 2*d+4*(h*h)=4*(1+x) := by omega
theorem square (x y v : Int) :
 (x-y*v)*(x-y*v)+x*y*v+x*y*v=x*x+y*y*v*v := by norm170
theorem nonnegForm (x y : Int) (p : 0 ≤ x) (h : x=y) : ¬ y<0 := by omega
theorem modeSum (p m : Int) : p*p+m*m=(p+m)*(p+m)-(p*m+p*m) := by norm170
theorem penning (a z x y k : Int) (h : 2*y=z+2*a) (j : x=k-2*y) :
 x+(z-a)=k-3*a := by omega
theorem commonMode (q p e : Int) (h : q+p=0) : q*e+p*e=0 := by rw [← Int.add_mul,h,Int.zero_mul]
theorem relative (a b m n : Int) :
 (m+n)*(m*a*a+n*b*b)-(m*a+n*b)*(m*a+n*b)=m*n*(a-b)*(a-b) := by norm170
theorem crossRadiation (x y : Int) :
 (x+y)*(x+y)-(x-y)*(x-y)=(x+x+x+x)*y := by norm170
theorem traceless (e p : Int) (h : e=3*p) : -e+3*p=0 := by omega
theorem heat (d v p : Int) (h : v+p=d) : d-v=p := by omega
theorem countLaw (x y n : Int) : (x-n)-(y-n)=x-y := by omega
theorem timing (x y u v : Int) : (x-u)-(y-v)=x-y-(u-v) := by omega
#print axioms grouped
#print axioms pairCov
#print axioms addCross
#print axioms bilinearNat
#print axioms massLaw
#print axioms cap
#print axioms boundary
#print axioms recoil
#print axioms ward
#print axioms shell
#print axioms weightedShell
#print axioms metric
#print axioms trace
#print axioms radiation
#print axioms expansion
#print axioms energy
#print axioms tide
#print axioms filteredVar
#print axioms gram
#print axioms riccati
#print axioms square
#print axioms nonnegForm
#print axioms modeSum
#print axioms penning
#print axioms commonMode
#print axioms relative
#print axioms crossRadiation
#print axioms traceless
#print axioms heat
#print axioms countLaw
#print axioms timing
end Recoil
