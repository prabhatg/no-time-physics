import Std
namespace Shared
set_option maxHeartbeats 4000000
macro "norm176" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))
-- Rational slope q/d in turns per turn. A lift must have integer winding.
theorem compact (q d : Int) (h : ∃ n : Int, q=d*n) : d ∣ q := h
theorem unitLattice (q d : Nat) (a : d ∣ q) (b : Nat.gcd d q = 1) : d=1 := by
  have r := Nat.dvd_gcd (Nat.dvd_refl d) a
  rw [b] at r
  exact Nat.eq_one_of_dvd_one r
-- An additive cycle in any length in the integer lift. Gluing arbitrary transports.
def seqmul {A : Type} (op : A → A → A) (x : A) : List A → A
| [] => x
| a::l => seqmul op (op x a) l
theorem commonTail {A : Type} (op : A → A → A) (kernel : A → A → Int)
    (same : ∀ x y a, kernel (op x a) (op y a)=kernel x y)
    (l : List A) (x y : A) :
    kernel (seqmul op x l) (seqmul op y l)=kernel x y := by
  induction l generalizing x y with
  | nil => rfl
  | cons a l ih =>
    simp only [seqmul]
    exact (ih _ _).trans (same _ _ _)
theorem conserved (q x y r : Int) (a : q=x+y) (b : x+y=r) : q=r := by omega
theorem current (q l r : Int) : (q-l)+(l-r)=q-r := by omega
theorem neutral (n p : Int) : n-n+(0:Int)*p=0 := by simp
theorem closed (x y z t : Int) : (x-y)+(y-z)+(z-t)+(t-x)=0 := by omega
theorem fork (E B raw stem : Int) (h : raw=E) (g : stem=31*E+B) :
    32*raw-stem=E-B := by omega
theorem boost (x y : Int) :
    (5*x+3*y)^2-(3*x+5*y)^2=16*(x^2-y^2) := by
  simp only [Int.pow_succ,Int.pow_zero,Int.mul_one]
  have m5 (n : Int) : 5*n=n+n+n+n+n := by omega
  have m3 (n : Int) : 3*n=n+n+n := by omega
  have m16 (n : Int) : 16*n=(n+n+n+n)+(n+n+n+n)+(n+n+n+n)+(n+n+n+n) := by omega
  simp only [m3,m5,m16]
  norm176
theorem projected (a b d : Int) (h : 3*d=2*(a+b)) :
    -4*a+3*d= -2*(a-b) ∧ -4*b+3*d=2*(a-b) := by omega
theorem logscale (x y z : Int) (h : x+y+z=0) (c : Int) :
    c*x+c*y+c*z=0 := by rw [← Int.mul_add,← Int.mul_add,h]; simp
theorem sixth (a b c : Int) (h : a=270) (j : b= -27) (k : c=2) :
    a+4*b+9*c=180 ∧ a+16*b+81*c=0 ∧ a+64*b+729*c=0 := by omega
theorem positiveDeficit (a b : Int) (h : 0≤a) (g : 0≤b) (s : a+b≤0) :
    a=0 ∧ b=0 := by omega
theorem areaClock (n x y : Int) (g : n=x) (h : n=y) : x=y := by omega
theorem matterTrace (g t r l : Int) (h : g+r=t+l) : g-t=l-r := by omega
theorem vacuumCancel (g h t u c : Int) :
    (g+c)-(h+c)-(t-u)=g-h-t+u := by omega
theorem gaussCut (u v w : Int) (a : u+v=0) (b : w=u) : v+w=0 := by omega
theorem product (a b : Int) : (a+b)*(a-b)=a*a-b*b := by norm176
theorem entropyMass (a b d : Int) (h : a+d*b=1) : d*b=1-a := by omega
theorem heatGap (a : Int) (h : 0≤a) : 6≤2+12*a-(-4) := by omega
theorem traceFree (g h r t u l : Int) (x : g+r=t+l) (y : h+r=u+l) :
    g-h=t-u := by omega
theorem singlets (s f v w c a : Int)
    (h : w=s+f-4*v) (j : c=s+3*f+12*v) (k : a=2*s+11*f+124*v) :
    5*s=10*w-7*c+a ∧ 30*f= -25*w+33*c-4*a ∧ 120*v=5*w-9*c+2*a := by omega
theorem replace (s f : Int) :
    (s-1)+3*(f+1)=s+3*f+2 ∧ 2*(s-1)+11*(f+1)=2*s+11*f+9 := by omega
theorem hidden (h : Int) (a : 7464≤100*(1+3*h)) (b : 100*(1+3*h)≤7616) : h=25 := by omega
theorem noExact (k : Int) (a : 7539≤100*k) (b : 100*k≤7540) : False := by omega
theorem four (g : Int) (a : g≥4) : 15*g-44≥16 := by omega
theorem running (g : Int) (h : 43-8*g>0) : g≤5 := by omega
theorem traceRatio (a b : Int) (h : a+b=0) (s : 31*a+b=0) : a=0 ∧ b=0 := by omega
#print axioms compact
#print axioms unitLattice
#print axioms commonTail
#print axioms conserved
#print axioms current
#print axioms neutral
#print axioms closed
#print axioms fork
#print axioms boost
#print axioms projected
#print axioms logscale
#print axioms sixth
#print axioms positiveDeficit
#print axioms areaClock
#print axioms matterTrace
#print axioms vacuumCancel
#print axioms gaussCut
#print axioms product
#print axioms entropyMass
#print axioms heatGap
#print axioms traceFree
#print axioms singlets
#print axioms replace
#print axioms hidden
#print axioms noExact
#print axioms four
#print axioms running
#print axioms traceRatio
end Shared
