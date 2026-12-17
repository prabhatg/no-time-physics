import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
namespace Front

-- L integrates on [0,R]. Only linearity on displayed continuous functions is used.
structure Rule (L : (ℝ → ℝ) → ℝ) : Prop where
  lin : ∀ (a b : ℝ) (f g : ℝ → ℝ),
    L (fun u => a*f u+b*g u) = a*L f + b*L g

def m0 (w : ℝ → ℝ) := fun u => u*w u^2
def m1 (d : ℝ → ℝ) := fun u => u*d u^2

-- F and G are the two product derivatives, before use of the ODE.
def F (w d a : ℝ → ℝ) := fun u =>
  2*u*(w u^2+d u^2)+2*u^2*(w u*d u+d u*a u)
def H (w d a : ℝ → ℝ) := fun u =>
  w u*d u+u*(d u^2+w u*a u)+5*w u*d u

theorem finite (L : (ℝ → ℝ) → ℝ) (law : Rule L) (w d a : ℝ → ℝ) (R : ℝ)
    (ode : ∀ u, u*a u+6*d u+u*w u=0)
    (ftc1 : L (F w d a)=R^2*(w R^2+d R^2))
    (ftc2 : L (H w d a)=R*w R*d R+5*w R^2/2-5/2) :
    2*L (m0 w)-10*L (m1 d)=R^2*(w R^2+d R^2) ∧
    L (m1 d)-L (m0 w)=R*w R*d R+5*w R^2/2-5/2 := by
  have h : F w d a = fun u => 2*m0 w u + (-10)*m1 d u := by
    funext u
    unfold F m0 m1
    linear_combination 2*u*d u*(ode u)
  have k : H w d a = fun u => 1*m1 d u + (-1)*m0 w u := by
    funext u
    unfold H m0 m1
    linear_combination w u*(ode u)
  rw [h, law.lin] at ftc1
  rw [k, law.lin] at ftc2
  constructor <;> linarith

-- Absolute endpoint errors ≤ e imply quantitative convergence of BOTH moments.
theorem tail (m n e : ℝ)
    (a : -e ≤ 2*m-10*n ∧ 2*m-10*n ≤ e)
    (b : -e ≤ n-m+5/2 ∧ n-m+5/2 ≤ e) :
    (-11*e/8 ≤ m-25/8 ∧ m-25/8 ≤ 11*e/8) ∧
    (-3*e/8 ≤ n-5/8 ∧ n-5/8 ≤ 3*e/8) := by
  rcases a with ⟨a1,a2⟩
  rcases b with ⟨b1,b2⟩
  constructor <;> constructor <;> linarith

theorem zeroLimit (x : ℝ) (h : ∀ e : ℝ, 0<e → -e ≤ x ∧ x ≤ e) : x=0 := by
  rcases lt_trichotomy x 0 with a|a|a
  · have t := (h (-x/2) (by linarith)).1
    linarith
  · exact a
  · have t := (h (x/2) (by linarith)).2
    linarith

theorem moments (M N : ℝ)
    (approx : ∀ e : ℝ, 0<e → ∃ m n : ℝ,
      (-e ≤ m-M ∧ m-M ≤ e) ∧ (-e ≤ n-N ∧ n-N ≤ e) ∧
      (-e ≤ 2*m-10*n ∧ 2*m-10*n ≤ e) ∧ (-e ≤ n-m+5/2 ∧ n-m+5/2 ≤ e)) :
    M=5*N ∧ M-N=5/2 ∧ M=25/8 ∧ N=5/8 := by
  have both : ∀ e : ℝ, 0<e → (-e ≤ M-25/8 ∧ M-25/8 ≤ e) ∧
      (-e ≤ N-5/8 ∧ N-5/8 ≤ e) := by
    intro e h
    obtain ⟨m,n,⟨a,b⟩,⟨c,d⟩,i,j⟩ := approx (e/4) (by linarith)
    obtain ⟨⟨u,v⟩,⟨w,x⟩⟩ := tail m n (e/4) i j
    constructor <;> constructor <;> linarith
  have t := zeroLimit (M-25/8) (fun e h => (both e h).1)
  have s := zeroLimit (N-5/8) (fun e h => (both e h).2)
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

-- Angular mean w, derivative d and second derivative a. Apply FTC to
-- (R²-r²)r²d+2r³w. The angular divergence term averages to zero.
def radial (R : ℝ) (d a : ℝ → ℝ) := fun r => (R^2-r^2)*(2*r*d r+r^2*a r)
def bulk (w : ℝ → ℝ) := fun r => r^2*w r
theorem shell (L : (ℝ → ℝ) → ℝ) (law : Rule L) (w d a : ℝ → ℝ)
    (R : ℝ) (pos : R ≠ 0)
    (ftc : L (fun r => -2*r*r^2*d r + (R^2-r^2)*(2*r*d r+r^2*a r) +
       6*r^2*w r+2*r^3*d r) = 2*R^3*w R) :
    15/(2*R^5)*L (radial R d a)=15/R^2*(w R-3/R^3*L (bulk w)) := by
  have q : L (fun r => 1*radial R d a r + 6*bulk w r) = 2*R^3*w R := by
    rw [← ftc]
    congr 1
    funext r
    unfold radial bulk
    ring
  rw [law.lin] at q
  have h : L (radial R d a) = 2*R^3*w R-6*L (bulk w) := by linarith
  rw [h]
  field_simp
  ring

theorem normalEnergy (s p y k g ds : ℝ)
    (pde : ds+k*s=y^3*(1-y^4)/4-g*p) :
    32*s*ds-8*(1-y^4)*y^3*s = -32*k*s^2-32*g*s*p := by
  linear_combination 32*s*pde
theorem arrival (p lap k : ℝ) (nz : p ≠ 0) (atPeak : lap+p*k=0) :
    k= -lap/p := by field_simp; linarith
theorem fixedLoss (p lap k g : ℝ) (h : lap+p*k=0) :
    32*p*lap-32*g*p^2 = -32*(k+g)*p^2 := by linear_combination 32*p*h
theorem planar (p s l : ℝ) (boost : l^2+s^2=1) :
    p^2-(s*p)^2=(l*p)^2 := by linear_combination -p^2*boost
theorem trace (u p : ℝ) (sep : 16*p^2+u=1) :
    4-(4*u-32*p^2)=96*p^2 := by linarith
theorem endpoint (a b p q c : ℝ) :
    32*p*c*(b-a)+16*c*(b-a)*(q-p)=16*c*(p+q)*(b-a) := by ring
theorem cancel (a b p q c : ℝ) :
    16*c*(p+q)*(b-a)+16*c*(q+p)*(a-b)=0 := by ring
theorem shear (x y z : ℝ) :
    let s := x^2+y^2+z^2
    (x^2-s/3)^2+(y^2-s/3)^2+(z^2-s/3)^2+
    2*((x*y)^2+(x*z)^2+(y*z)^2)=2*s^2/3 := by dsimp; ring
-- One principal ray. l=s separation factor, q its expansion rate.
theorem ray (k t l q : ℝ) (a : l=1+t*k) (b : q*l=k) :
    q+t*q*k=k := by rw [a] at b; linarith
theorem spread (k t : ℝ) (h : 1+t*k ≠ 0) :
    k-k/(1+t*k)=t*k^2/(1+t*k) := by field_simp; ring
theorem anisotropy (k m t : ℝ) (a : 1+t*k ≠ 0) (b : 1+t*m ≠ 0) :
    m/(1+t*m)+(k-m)/(1+t*m)^2-k/(1+t*k)=
    t*(k-m)^2/((1+t*m)^2*(1+t*k)) := by field_simp; ring
theorem sumVariance (x y z m : ℝ) (a : 3*m=x+y+z) :
    3*(x^2+y^2+z^2)-9*m^2=(x-y)^2+(y-z)^2+(z-x)^2 := by
  linear_combination -(3*m+x+y+z)*a
theorem transport (q k a g : ℝ) (h : a=-k*q) :
    32*q*a-32*g*q^2= -32*(k+g)*q^2 := by rw [h]; ring
#print axioms finite
#print axioms tail
#print axioms zeroLimit
#print axioms moments
#print axioms shell
#print axioms normalEnergy
#print axioms arrival
#print axioms fixedLoss
#print axioms planar
#print axioms trace
#print axioms endpoint
#print axioms cancel
#print axioms shear
#print axioms ray
#print axioms spread
#print axioms anisotropy
#print axioms sumVariance
#print axioms transport
end Front
