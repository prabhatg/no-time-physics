import Std
namespace Relational
set_option maxHeartbeats 4000000
-- Identities after clearing denominators in the densitized Lagrangian.
theorem momenta (x y : Int) :
    2*((-x)*x+y*y)-(-(x*x)+y*y) = -((-x)*(-x))+y*y := by
  rw [Int.neg_mul, Int.neg_mul_neg]; omega
theorem legendre (x q e : Int) :
    2*((-x)*x+q*q)-(-(x*x)+q*q-e) = -((-x)*(-x))+q*q+e := by
  rw [Int.neg_mul, Int.neg_mul_neg]; omega
theorem lapse (k v N : Int) (h : k + N*N*v=0) : -k=N*N*v := by omega
theorem density (k v s : Int) (h : k+s*s*v=0) : k= -(s*s*v) := by omega
theorem cone (p q r u : Int) (h : -p*p+q*q+r+u=0) :
    p*p=q*q+r+u ∧ q*q=p*p-r-u := by rw [Int.neg_mul] at h; omega
theorem sq (q : Int) : 0≤q*q := by
  by_cases h : 0≤q
  · exact Int.mul_nonneg h h
  · have n : 0≤ -q := by omega
    have t := Int.mul_nonneg n n
    rw [Int.neg_mul_neg] at t
    exact t
theorem positive (p q r : Int) (h : p*p=q*q+r) (g : 0<r) : p≠0 := by
  have := sq q
  intro e
  rw [e, Int.zero_mul] at h
  omega
theorem gap (p q r : Int) (h : q*q=p*p-r) (lt : p*p<r) : False := by
  have := sq q
  omega
theorem branches (p q : Int) (h : p*p=q*q) : p=q ∨ p= -q := by
  have d : (p-q)*(p+q)=0 := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm q p]
    omega
  by_cases t : p-q=0
  · omega
  have e : p+q=0 := by
    by_cases g : p+q=0
    · exact g
    · exact False.elim (Int.mul_ne_zero t g d)
  omega
theorem relational (p q v w n : Int) (dx : v= -n*p) (dy : w=n*q) :
    p*w+q*v=0 := by
  rw [dx,dy,Int.neg_mul,Int.mul_neg,← Int.mul_assoc,← Int.mul_assoc,Int.mul_comm p n,
    Int.mul_comm q n, Int.mul_assoc,Int.mul_assoc, Int.mul_comm q p]; omega
theorem expanding (p q : Int) (h : p<0) (s : q>0) (a : p*p=q*q) : p= -q := by
  have := branches p q a
  omega
theorem planeWave (p q r : Int) (h : p*p=q*q+r) :
    -(p*p)-(-(q*q))+r=0 := by omega
theorem timeDependent (a w b : Int) (a0 : a≠0) (w0 : w≠0)
    (imaginary : a*w=b) : b≠0 := by rw [← imaginary]; exact Int.mul_ne_zero a0 w0
theorem continuity (fluid scalar exchange expansion dilution : Int)
    (f : fluid+expansion=exchange) (s : scalar+dilution= -exchange) :
    fluid+scalar+expansion+dilution=0 := by omega
theorem friction (p v h f : Int) (a : p+3*h*v= -f) : p= -3*h*v-f := by
  rw [Int.neg_mul,Int.neg_mul]; omega
theorem darksign (u v : Int) (h : u+v=0) : 8*u+2*v=6*u := by omega
theorem triplet (u v : Int) (h : u=0) : 8*u+2*v=2*(u+v) := by omega
theorem invisible (u v : Int) (s : 8*u+2*v=0) (c : u+v=0) :
    u=0 ∧ v=0 := by omega
theorem rolling (d g v : Int) (h : v=g*d) : d*v=g*(d*d) := by
  rw [h,← Int.mul_assoc,Int.mul_comm d g,Int.mul_assoc]
theorem velocity (d g v : Int) (h : v=g*d) : v*v=g*(d*v) := by
  calc v*v = (g*d)*v := congrArg (fun t => t*v) h
       _ = _ := Int.mul_assoc _ _ _
theorem force (s k h eta : Int) (e : eta*(1+s*h)=s*k) :
    eta=s*k-eta*(s*h) := by rw [Int.mul_add,Int.mul_one] at e; omega
theorem lower (d s k : Int) (u : d≤s) (p : 0≤k) : d*k≤s*k :=
  Int.mul_le_mul_of_nonneg_right u p
theorem branchDim (m r : Nat) (h : m+r=52) (q : r=21) : m+5=36 := by omega
theorem more (a b : Nat) (x : a=31+32+7) (y : b+9=a+5) : b=66 := by omega
theorem tangent : 36+221+4+1-2*13=236 := by decide +kernel
theorem cut (d : Nat) (a : d≤36+176) : d≤212 := by omega
#print axioms momenta
#print axioms legendre
#print axioms lapse
#print axioms density
#print axioms cone
#print axioms sq
#print axioms positive
#print axioms gap
#print axioms branches
#print axioms relational
#print axioms expanding
#print axioms planeWave
#print axioms timeDependent
#print axioms continuity
#print axioms friction
#print axioms darksign
#print axioms triplet
#print axioms invisible
#print axioms rolling
#print axioms velocity
#print axioms force
#print axioms lower
#print axioms branchDim
#print axioms more
#print axioms tangent
#print axioms cut
end Relational
