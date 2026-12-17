import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bound
-- A diagonal squared mass pair a,b, link norms x,y, and norm h of the cross term.
theorem complex (p q r s : ℝ) :
    (p+r)^2+(q-s)^2 ≤ 2*(p^2+q^2+r^2+s^2) := by
  nlinarith [sq_nonneg (p-r), sq_nonneg (q+s)]

structure Link where
  a : ℝ
  b : ℝ
  x : ℝ
  y : ℝ
  h : ℝ
  ha : 0 ≤ a
  hb : 0 ≤ b
  hx : 0 ≤ x
  hy : 0 ≤ y
  hh : 0 ≤ h
  hu : h ≤ 2*(a*x+b*y)

noncomputable section
def n (l : Link) := (l.x+l.y)/2
def p (l : Link) := (l.b*l.x+l.a*l.y+l.h)/2
def loss (t : ℝ) (l : Link) :=
  (l.b*(t+l.a)*l.x + l.a*(t+l.b)*l.y+t*l.h)/(2*((t+l.a)*(t+l.b)))

theorem localBounds (l : Link) (t : ℝ) (ht : 0<t) :
    0 ≤ loss t l ∧ loss t l ≤ 2*n l ∧ t*loss t l ≤ p l := by
  rcases l with ⟨a,b,x,y,h,ha,hb,hx,hy,hh,hu⟩
  unfold loss n p
  dsimp
  have hd : 0 < 2*((t+a)*(t+b)) := by positivity
  refine ⟨by positivity, ?_, ?_⟩
  · apply (div_le_iff₀ hd).2
    have e : 0 ≤ 2*t^2*(x+y)+t*(b*x+a*y)+a*b*(x+y) := by positivity
    linarith only [e, mul_le_mul_of_nonneg_left hu ht.le]
  · rw [← mul_div_assoc]
    apply (div_le_iff₀ hd).2
    have e : 0 ≤ b^2*(t+a)*x + a^2*(t+b)*y + h*(t*(a+b)+a*b) := by positivity
    linarith only [e]

def total (f : Link → ℝ) : List Link → ℝ
  | [] => 0
  | l::ls => f l + total f ls

theorem allBounds (t : ℝ) (ht : 0<t) (ls : List Link) :
    0 ≤ total (loss t) ls ∧ total (loss t) ls ≤ 2*total n ls ∧
      t * total (loss t) ls ≤ total p ls := by
  induction ls with
  | nil => simp [total]
  | cons l ls ih =>
    obtain ⟨a,b,c⟩ := localBounds l t ht
    obtain ⟨d,e,f⟩ := ih
    simp only [total]
    exact ⟨add_nonneg a d,by linarith,by linarith⟩

theorem geometric (t : ℝ) (ht : 0<t) (ls : List Link) :
    t*(total (loss t) ls)^2 ≤ 2*total n ls*total p ls := by
  obtain ⟨a,b,c⟩ := allBounds t ht ls
  have h := mul_nonneg ht.le a
  have u := mul_le_mul_of_nonneg_right b h
  have v := mul_le_mul_of_nonneg_left c (le_trans a b)
  linarith only [u,v]

theorem traceLog (a b h x : ℝ) :
    (a+h*x+b*x^2)^2=a^2+2*a*h*x+2*(a*b+h^2/2)*x^2+2*h*b*x^3+b^2*x^4 := by ring
theorem reverse (z : ℝ) :
    8*(1-z)+(1+z)^2=(z-3)^2 := by ring
theorem zeroModes (N left right common gap : ℝ)
    (h : left+right-common ≤ N) (l : gap ≤ left) (r : gap ≤ right) :
    2*gap-common ≤ N := by linarith
theorem massGap (P left right gap weight : ℝ) (hg : 0 ≤ gap)
    (h : gap*(left+right) ≤ 2*P) (l : weight ≤ left) (r : weight ≤ right) :
    gap*weight ≤ P := by nlinarith
theorem affine (x y z a b : ℝ) :
    (x+a-b)-2*(y+a)+(z+a+b)=x-2*y+z := by ring
theorem residual (x y z v : ℝ) (a : x≤v) (b : -v≤y) (c : z≤v) :
    x-2*y+z ≤ 4*v := by linarith
-- Normalized U/n and V/(V0*n) are each at most r², with the square root folded into r.
theorem transfer (eps r v : ℝ) (e : 0 ≤ eps) (s : 0 ≤ r)
    (lo : 1-eps*r ≤ v) (hi : v ≤ r^2)
    (k : ℝ) (margin : k^2+eps*k ≤ 1) : k ≤ r := by
  by_contra! h
  have u := mul_pos (sub_pos.mpr h) (show 0 < k+r+eps by linarith)
  linarith
theorem folded (n U R v loss eps : ℝ) (hn : 1≤n) (hu : U≤R)
    (ambient : loss^2 ≤ eps^2*n*U) (a : n-loss≤v) (b : v≤R)
    (hr : R<1) (small : eps^2*R < (1-R)^2) : False := by
  have u := mul_le_mul_of_nonneg_left hu (mul_nonneg (sq_nonneg eps) (show 0 ≤ n by linarith))
  have j : n*(1-R) ≤ loss := by nlinarith
  have e := mul_lt_mul_of_pos_left small (show 0 < n by linarith)
  have f : n*(1-R)^2 ≤ (n*(1-R))^2 := by
    nlinarith [mul_nonneg (show 0≤n^2-n by nlinarith) (sq_nonneg (1-R))]
  have g : (n*(1-R))^2 ≤ loss^2 := by nlinarith [mul_nonneg (show 0≤n by linarith) (show 0≤1-R by linarith)]
  linarith
theorem projected (P t drift : ℝ) (h : P≤37.99) (a : 31.17≤t) (b : 1.333≤drift) :
    P-t*drift < -0.25 := by nlinarith
theorem strongGap (x I J : ℝ) (h : x≤21.25) (a : 21.5<I-J) :
    x-I+J < -0.25 := by linarith
theorem seven (nD nU nQ : ℤ)
    (budget : nD+nU+nQ ≤ 5) (rich : nD+nU+2*nQ≥7) (pair : nQ=2) :
    nD+nU+2*nQ=7 := by omega
theorem aligned (total light gain : ℝ) (avg : 7*light≤total)
    (trial : total-2*light≤gain) : 5*total ≤ 7*gain := by linarith
theorem cusp (total gain : ℝ) (pos : 0<total) (h : 5*total ≤ 7*gain) :
    -total < gain ∧ 0 < gain := by constructor <;> linarith
theorem drag (v u c : ℝ) (a : 0<c) (der : u+3*v≤ -3*c)
    (zero : v=0) : u<0 := by linarith
theorem smoothRival (z : ℝ) : z^2*(3-2*z)-1= -(z-1)^2*(2*z+1) := by ring
theorem phase (k dt q : ℝ) : k*(q*dt)=(k*q)*dt := by ring
theorem ruler (rho volume q : ℝ) : rho*(q^4*volume)=(rho*q^4)*volume := by ring
end
end Bound

namespace Bound
variable {G U : Type} [Group G] [CommGroup U]
-- Character action on a phase, conjugate phase and bilinear.
theorem phaseProduct (χ : G →* U) (g : G) (x y : U) :
    (χ g*x)*((χ g)⁻¹*y)=x*y := by
  rw [mul_mul_mul_comm, mul_inv_cancel, one_mul]
theorem criterion (χ ψ : G →* U) (k : ℕ) :
    (∀ g : G, χ g * (χ g * (χ g)⁻¹)^k * ψ g = 1) ↔
    (∀ g : G, χ g * ψ g = 1) := by simp
theorem distinct (χ ψ : G →* U) (g : G) (h : χ g ≠ 1)
    (h2 : χ g ^ 2 * ψ g = 1) : χ g * ψ g ≠ 1 := by
  intro hg
  rw [pow_two, mul_assoc, hg, mul_one] at h2
  exact h h2
theorem fixedBackground (p q : ℕ) (h : 2*p=2*q) :
    2*p+2*q=4*p := by omega
theorem contracted (p q : ℕ) (h : p=1) (j : q=1) : 2*p+2*q-2=2 := by omega
theorem commonImpossible (q : ℤ) : 3*q+2 ≠ 1 := by omega
theorem harmonic (x : ℝ) : (1+x)^2=1+2*x+x^2 := by ring
theorem schur (m b c f : ℝ) :
    (0:ℝ)*m-(b*f)*(c*f)= -(b*c)*f^2 := by ring
theorem portalCost (a b m : ℝ) :
    2*m^2*(a*b) ≤ m^2*(a^2+b^2) := by
  nlinarith [mul_nonneg (sq_nonneg m) (sq_nonneg (a-b))]
theorem heavyScalar (m s h x : ℝ) :
    (m*s-h*x^2)^2/2-h^2*x^4/2=m^2*s^2/2-m*h*s*x^2 := by ring
theorem traceWeight (p m E occ : ℝ) (he : 0<E) (ho : 0≤occ) :
    0 ≤ p^2*(m^2/E)*occ := by positivity
theorem traceSum (l : List ℝ) (h : ∀ x ∈ l, 0 ≤ x) : 0 ≤ l.sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [List.sum_cons]
    exact add_nonneg (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))
theorem entropy (w : ℝ) (h : 0≤w) : |1-3*w| ≤ (1+w)^2 := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (w-1/2)]
theorem traceCap (w r : ℝ) (h : 0≤w) (hr : 0≤r) :
    r*|r*(1-3*w)| ≤ (r*(1+w))^2 := by
  rw [abs_mul,abs_of_nonneg hr]
  nlinarith [mul_le_mul_of_nonneg_left (entropy w h) (sq_nonneg r)]
theorem scaleRedundancy (g f m l r : ℝ) (h : g*f^2=m*l) :
    (r*g)*f^2=m*(r*l) := by linear_combination r*h
end Bound
#print axioms Bound.complex
#print axioms Bound.localBounds
#print axioms Bound.allBounds
#print axioms Bound.geometric
#print axioms Bound.traceLog
#print axioms Bound.reverse
#print axioms Bound.zeroModes
#print axioms Bound.massGap
#print axioms Bound.affine
#print axioms Bound.residual
#print axioms Bound.transfer
#print axioms Bound.folded
#print axioms Bound.projected
#print axioms Bound.strongGap
#print axioms Bound.seven
#print axioms Bound.aligned
#print axioms Bound.cusp
#print axioms Bound.drag
#print axioms Bound.smoothRival
#print axioms Bound.phase
#print axioms Bound.ruler
#print axioms Bound.phaseProduct
#print axioms Bound.criterion
#print axioms Bound.distinct
#print axioms Bound.fixedBackground
#print axioms Bound.contracted
#print axioms Bound.commonImpossible
#print axioms Bound.harmonic
#print axioms Bound.schur
#print axioms Bound.portalCost
#print axioms Bound.heavyScalar
#print axioms Bound.traceWeight
#print axioms Bound.traceSum
#print axioms Bound.entropy
#print axioms Bound.traceCap
#print axioms Bound.scaleRedundancy
