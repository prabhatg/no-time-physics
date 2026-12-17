import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Pinned

section
variable {U : Type} [CommGroup U]
-- A PQ rotation multiplies the mass determinant by the product of the characters.
theorem unitWinding (h : U) (d u q : ℤ) (hw : d+u+2*q=1) :
    h^d*h^u*(h^q)^2=h := by
  rw [sq, ← zpow_add, ← zpow_add, ← zpow_add]
  have eq : d+u+(q+q)=1 := by omega
  rw [eq,zpow_one]

theorem thetaShift (h z : U) (hh : h^2=1) (ne : h≠1)
    (d u q : ℤ) (hw : d+u+2*q=1) :
    z*(h^d*h^u*(h^q)^2)=z*h ∧ z*h≠z ∧ z*h*h=z := by
  rw [unitWinding h d u q hw]
  refine ⟨rfl, ?_, ?_⟩
  · intro he
    exact ne (mul_left_cancel (show z*h=z*1 by simpa using he))
  · rw [mul_assoc, ← sq, hh, mul_one]

theorem sevenMinus (h : U) (hh : h^2=1) : h^7=h := by
  rw [show (7:ℕ)=2*3+1 by decide,pow_succ,pow_mul,hh,one_pow,one_mul]
end

theorem threshold (D Q U : ℝ) (hd : 0<D) (hq : 0<Q) (hu : 0<U) :
    1/D < 4/Q+2/U ↔ Q*U<D*(4*U+2*Q) := by
  field_simp
  rw [div_lt_div_iff₀ hd (mul_pos hq hu), one_mul, mul_comm D]

theorem chamber (m t g : ℝ) (small : 7*m ≤ t) (trial : t-2*m≤g) :
    5*t ≤ 7*g := by linarith

theorem radial (v p acc g eps centrifugal tree : ℝ) (eqn : acc+3*v=3*(p+g+tree)+centrifugal)
    (push : 5 ≤ 7*g) (trace : -eps≤p) (pos : 0≤centrifugal) (h : 0≤tree) :
    3*(5/7-eps)≤acc+3*v := by linarith

theorem backwards (v acc f : ℝ) (h : 3*f≤acc+3*v) (hv : v≤0) :
    3*f≤acc-3*v := by linarith

theorem timeWindow (t a b : ℝ) (h : t=a+b) (left : a≤1) (right : b≤3.834) :
    t<5.857 := by linarith

theorem velocity (g v acc : ℝ) (eqn : acc=3*(g-v)) (hg : g≤1) (hv : 1≤v) :
    acc≤0 := by linarith

theorem kernelRoots (h k p m : ℝ) (eq : h^2=k+9/4) (hp : p=h-3/2) (hm : m= -h-3/2) :
    p^2+3*p=k ∧ m^2+3*m=k := by
  subst p; subst m; constructor <;> linarith

theorem rms (s t b e : ℝ) (hs : 0≤s) (ht : 0≤t) (unc : b^2 ≤ 4*s*t)
    (x : s≤e) (y : t≤e) (big : 2*e<b) : False := by
  have z : s*t ≤ e*e := mul_le_mul x y ht (le_trans hs x)
  nlinarith

theorem kinetic (q k eta s : ℝ) (unc : (eta*(1-q))^2≤4*k*s)
    (trig : s≤2*q) (kn : 0≤k) : (eta*(1-q))^2≤8*k*q := by
  nlinarith [mul_le_mul_of_nonneg_left trig kn]

theorem virial (q k acc g2 kg eta l d : ℝ)
    (eqn : acc=k-kg+eta^2*(1-q)/4 + l*(2*q-g2))
    (tail : kg≤d*k) (spread : g2≤d*q) (pos : 0≤l) (localQ : q≤1) :
    (1-d)*k + (2-d)*l*q ≤ acc := by
  nlinarith [mul_le_mul_of_nonneg_left spread pos, mul_nonneg (sq_nonneg eta) (sub_nonneg.mpr localQ)]

theorem squareBound (k q l h : ℝ) (unc : h^2≤8*k*q)
    (kn : 0≤k) (qn : 0≤q) :
    l*h/2 ≤ k+l^2*q/2 := by
  have x : 0≤k+l^2*q/2 := by positivity
  have y : (l*h/2)^2≤(k+l^2*q/2)^2 := by
    nlinarith [mul_le_mul_of_nonneg_left unc (sq_nonneg l),sq_nonneg (k-l^2*q/2)]
  nlinarith

theorem source (acc k q l d h : ℝ) (a : (1-d)*k + (2-d)*l^2*q ≤ acc)
    (b : l*h/2 ≤ k+l^2*q/2) (hd : d≤1) (hq : 0≤q) :
    (1-d)*l^2*q/2+(1-d)*l*h/2 ≤ acc := by
  nlinarith [mul_le_mul_of_nonneg_left b (sub_nonneg.mpr hd),mul_nonneg (sq_nonneg l) hq]

theorem midpoint (v : ℝ) : 0≤v ∨ 0≤ -v := by rcases le_total 0 v with h|h <;> [left;right] <;> linarith
theorem compactExit (q d c e : ℝ) (hc : 0<c) (small : q≤0.005)
    (lower : d*(e/2-1)≤c*q) (large : 0.005*c<d*(e/2-1)) : False := by
  nlinarith

theorem harmonic (s c : ℝ) (h : s^2+c^2=1) : s^2=2*(1-c)-(1-c)^2 := by linarith

theorem modeShare : (600000:ℝ)/825000=8/11 := by norm_num
theorem massForce (lambda2 F d S r : ℝ) (h : lambda2*F^2 = d*S*r) :
    lambda2*F^2*11=8*S*r+(11*d-8)*S*r := by linear_combination 11*h

theorem lightBox (u q C l S x : ℝ) (hc : 0≤C) (small : 5*q+2*u≤0.7*l)
    (h : S*x=C*(5*q+2*u)) : S*x≤0.7*C*l := by
  nlinarith [mul_le_mul_of_nonneg_left small hc]

theorem portal (z D : ℝ) : D*(1-(1+z)^2)= -D*z*(2+z) := by ring
theorem portalLock (z D F U M mp beta S : ℝ)
    (f : F^2=M*mp) (force : S*M=4*beta*D*z*(2+z))
    (mass : U*F^2=4*D*z*(1+z)) :
    U*mp*beta*M*(2+z)=S*M*(1+z) := by
  linear_combination U*beta*(2+z)*f * (-1) + beta*(2+z)*mass - (1+z)*force

theorem portalSign (z D : ℝ) (h : 0<D) (hz : 0<z) :
    0<4*D*z*(1+z) := by positivity

theorem orthogonal (x y vx vy : ℝ) :
    (x*vx+y*vy)^2+(x*vy-y*vx)^2=(x^2+y^2)*(vx^2+vy^2) := by ring
theorem sourceDegeneracy (J E d : ℝ) : (J+d)+(E-d)=J+E := by ring
theorem scale (H t q : ℝ) : H*(t*q)=(H*q)*t := by ring
theorem wall (sigma A rho V q : ℝ) :
    (sigma*q)*A*(rho*V)=sigma*A*(rho*q*V) := by ring
end Pinned
#print axioms Pinned.unitWinding
#print axioms Pinned.thetaShift
#print axioms Pinned.sevenMinus
#print axioms Pinned.threshold
#print axioms Pinned.chamber
#print axioms Pinned.radial
#print axioms Pinned.backwards
#print axioms Pinned.timeWindow
#print axioms Pinned.velocity
#print axioms Pinned.kernelRoots
#print axioms Pinned.rms
#print axioms Pinned.kinetic
#print axioms Pinned.virial
#print axioms Pinned.squareBound
#print axioms Pinned.source
#print axioms Pinned.midpoint
#print axioms Pinned.compactExit
#print axioms Pinned.harmonic
#print axioms Pinned.modeShare
#print axioms Pinned.massForce
#print axioms Pinned.lightBox
#print axioms Pinned.portal
#print axioms Pinned.portalLock
#print axioms Pinned.portalSign
#print axioms Pinned.orthogonal
#print axioms Pinned.sourceDegeneracy
#print axioms Pinned.scale
#print axioms Pinned.wall
