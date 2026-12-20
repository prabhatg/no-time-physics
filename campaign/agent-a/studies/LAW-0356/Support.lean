import Mathlib
namespace S356
open Finset
noncomputable section

-- left and right matrix elements of ad_H in a spectral representation
def gapPower (g : ℝ) : ℕ → ℝ → ℝ
| 0, z => z
| n+1, z => g * gapPower g n z

theorem iterate (g z : ℝ) (n : ℕ) : gapPower g n z = g^n*z := by
  induction n with
  | zero => simp [gapPower]
  | succ n ih => rw [gapPower, ih, pow_succ]; ring

def term (d f y : ℝ) (k : ℕ) := d^k*f*y
theorem first (d f y : ℝ) :
    f * (d*y) - (-d*y) * f = 2*term d f y 1 := by unfold term;ring
theorem third (d f y : ℝ) :
    (-d*f)*(d^2*y)-((-d)^2*y)*(d*f) = -2*term d f y 3 := by unfold term;ring

variable {ι : Type} [Fintype ι]
def moment (d f y : ι → ℝ) (k : ℕ) := ∑ i, term (d i) (f i) (y i) k

theorem zeroMoment (d f y : ι → ℝ)
    (h : ∑ i, (f i * (d i*y i) - (-d i*y i) * f i) = 0) :
    moment d f y 1 = 0 := by
  simp_rw [first, ← Finset.mul_sum] at h
  unfold moment
  linarith

theorem cubicMoment (d f y : ι → ℝ) (r : ℝ)
    (h : ∑ i, ((-d i*f i)*((d i)^2*y i)-((-d i)^2*y i)*(d i*f i)) = -r) :
    moment d f y 3 = r/2 := by
  simp_rw [third, ← Finset.mul_sum] at h
  unfold moment
  linarith

-- A one-frequency closure cannot give zero first and nonzero third moment.
theorem singleGap (d f y : ι → ℝ) (l : ℝ)
    (supp : ∀ i, (d i)^2 = l ∨ f i * y i = 0)
    (h : moment d f y 1 = 0) : moment d f y 3 = 0 := by
  have t : moment d f y 3 = l * moment d f y 1 := by
    unfold moment
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    unfold term
    rcases supp i with g|g
    · rw [← g];ring
    · rw [mul_assoc ((d i)^3),mul_assoc ((d i)^1),g];ring
  rw [t,h,mul_zero]

theorem twoGaps (a b x y : ℝ) (h : a*x+b*y=0) :
    a^3*x+b^3*y=(a^2-b^2)*(a*x) := by
  linear_combination b^2*h

theorem residualBound (r s w v : ℝ) (a : 0 ≤ w) (b : 0 ≤ v)
    (h : |r-s| ≤ w*v) : |r| ≤ |s|+w*v ∧ 0 ≤ w*v := by
  refine ⟨?_,mul_nonneg a b⟩
  have g := abs_add_le (r-s) s
  rw [sub_add_cancel] at g
  linarith

section
variable {R : Type} [Ring R]
def comm (a b : R) := a*b-b*a
theorem split (x u v : R) : comm x (u+v) = comm x u + comm x v := by
  unfold comm; noncomm_ring
theorem leibniz (x u v : R) : comm x (u*v) = comm x u*v+u*comm x v := by
  unfold comm; noncomm_ring
theorem localFirst (f k y : R) (a : comm f k=0) (b : comm f y=0) :
    comm f (comm k y) = 0 := by
  have r : comm f (comm k y) = comm f k*y+k*comm f y-comm f y*k-y*comm f k := by
    unfold comm;noncomm_ring
  simp [r,a,b]
-- X=[H,F], Y=[H,cos b]. Free generators separate.
theorem localThird (T V X Y u v : R) (h : comm X (comm T Y)=0)
    (k : comm V Y = u*v) (d : comm X u=0) :
    comm X (comm (T+V) Y) = u * comm X v := by
  have g : comm (T+V) Y = comm T Y + comm V Y := by unfold comm;noncomm_ring
  rw [g,split,h,k,leibniz,d,zero_mul,zero_add,zero_add]
theorem aliasTerm (T V X Y : R) :
    comm X (comm (T+V) Y) - comm X (comm V Y) = comm X (comm T Y) := by
  unfold comm;noncomm_ring
end

theorem spectralScale (h b l j s c : ℝ) :
    -h^2*(l*j)*(-s)*(-b*c)*h^2 = -(h^4*b*l*(j*s*c)) := by ring
theorem matched (q p dp j : ℝ) (hp : p≠0) :
    q*dp*j = dp/p*(q*p*j) := by field_simp
theorem oddPair (j s : ℝ) : j+(-j)=0 ∧ (j*s+(-j)*(-s))/2=j*s := by
  constructor <;> ring
theorem shifted (V : ℝ → ℝ) (x u d : ℝ) :
    V ((x-d)+(u+d)) = V (x+u) := by congr 1;ring
theorem balance (f k x : ℝ) (h : f+k*x=0) : k*x= -f := by linarith
theorem inertial (f k x m z : ℝ) (h : (k-m*z)*x+f=0) :
    f+k*x=m*z*x := by linarith
theorem forceSplit (f k x m v w : ℝ) (h : f+k*x= -m*(v-w)) :
    f+k*x+m*v=m*w := by linarith
theorem source (j t g : ℝ) (h : j+t=0) (k : g-t=0) : j= -g := by linarith
theorem freeReference (j t : ℝ) (h : j+t=0) (k : t=0) : j=0 := by linarith
theorem stiffness (A B C u v s : ℝ) (h : A*u+B*v=0) (k : B*u+C*v=s) :
    (A*C-B^2)*u= -B*s ∧ (A*C-B^2)*v=A*s := by
  constructor
  · linear_combination C*h-B*k
  · linear_combination A*k-B*h
theorem safe (A B C x y : ℝ) :
    A*(A*x^2+2*B*x*y+C*y^2)=(A*x+B*y)^2+(A*C-B^2)*y^2 := by ring
theorem poleZero (A B C : ℝ) (h : B≠0) :
    (A-C)*(C-C)-B^2 ≠ 0 := by simpa using pow_ne_zero 2 h
theorem resonance (b k z : ℝ) (h : b=k*z) : b-k*z=0 := by linarith
theorem work (x r : ℝ) : (x*r)^2=x^2*r^2 := by ring
theorem paidKinetic (i d v w k : ℝ) :
    i*(v-k*w)^2+d*w^2=i*v^2-2*i*k*v*w+(d+i*k^2)*w^2 := by ring
theorem kineticDet (i d k : ℝ) : i*(d+i*k^2)-(-i*k)^2=i*d := by ring
theorem localMismatch (a b : ℝ) (h : a+b=0) (k : a≠0) : a≠b := by
  intro t
  apply k
  linarith
theorem timePower (a t : ℝ) : (a*t)^4=a^4*t^4 := by ring
theorem rulerDiff (t l : ℝ) : (t+l)^2-(t-l)^2=4*t*l := by ring
theorem cube (c a b : ℝ) :
    c*((a+b)^3-(a-b)^3)=2*c*b*(3*a^2+b^2) := by ring
end
end S356
#print axioms S356.iterate
#print axioms S356.first
#print axioms S356.third
#print axioms S356.zeroMoment
#print axioms S356.cubicMoment
#print axioms S356.singleGap
#print axioms S356.twoGaps
#print axioms S356.residualBound
#print axioms S356.split
#print axioms S356.leibniz
#print axioms S356.localFirst
#print axioms S356.localThird
#print axioms S356.aliasTerm
#print axioms S356.spectralScale
#print axioms S356.matched
#print axioms S356.oddPair
#print axioms S356.shifted
#print axioms S356.balance
#print axioms S356.inertial
#print axioms S356.forceSplit
#print axioms S356.source
#print axioms S356.freeReference
#print axioms S356.stiffness
#print axioms S356.safe
#print axioms S356.poleZero
#print axioms S356.resonance
#print axioms S356.work
#print axioms S356.paidKinetic
#print axioms S356.kineticDet
#print axioms S356.localMismatch
#print axioms S356.timePower
#print axioms S356.rulerDiff
#print axioms S356.cube
