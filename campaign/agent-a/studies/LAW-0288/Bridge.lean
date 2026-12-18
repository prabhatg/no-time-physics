import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Bridge
open Finset

-- C is an orthonormal change of basis (rows indexed by initial modes).
variable {ι : Type} [Fintype ι] [DecidableEq ι]

theorem project (C : ι → ι → ℝ) (w : ι → ℝ)
    (ortho : ∀ i j, ∑ r, C i r * C j r = if i=j then 1 else 0) (i : ι) :
    ∑ r, C i r * (∑ j, w j * C j r) = w i := by
  simp_rw [mul_sum]
  rw [sum_comm]
  have eq : ∀ j, ∑ r, C i r * (w j * C j r) = w j * (if i=j then 1 else 0) := by
    intro j
    rw [← ortho, mul_sum]
    apply sum_congr rfl
    intro r _
    ring
  simp_rw [eq]
  simp

theorem parseval (C : ι → ι → ℝ) (w : ι → ℝ)
    (ortho : ∀ i j, ∑ r, C i r * C j r = if i=j then 1 else 0) :
    ∑ r, (∑ j, w j * C j r)^2 = ∑ j, (w j)^2 := by
  simp_rw [sq, sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  simp_rw [mul_assoc]
  rw [← mul_sum, project C w ortho]

-- e is the metric component. w is the e row of B−I in the
-- original basis. z_r = t / (frequency_r)^2.
theorem moments (C : ι → ι → ℝ) (w z : ι → ℝ) (e : ι)
    (ortho : ∀ i j, ∑ r, C i r * C j r = if i=j then 1 else 0)
    (row : ∀ r, ∑ j, w j * C j r = (z r-1)*C e r) (diag : w e=0) :
    (∑ r, C e r ^2) = 1 ∧ (∑ r, C e r ^2 * (z r-1)) = 0 ∧
    (∑ r, C e r ^2 * (z r-1)^2) = ∑ j, w j ^2 := by
  refine ⟨?_,?_,?_⟩
  · simpa [sq] using ortho e e
  · rw [← diag, ← project C w ortho e]
    apply sum_congr rfl
    intro r _
    rw [row]
    ring
  · rw [← parseval C w ortho]
    apply sum_congr rfl
    intro r _
    rw [row]
    ring

-- Static reduced scalar equations in frequency-rescaled coordinates:
-- b_i = sqrt(t) g_i/(sqrt(Z) Ω_i). Include b_e = 0.
omit [DecidableEq ι] in
theorem static_response (b x : ι → ℝ) (R : ℝ)
    (field : ∀ i, x i = b i * R) (readout : 3*(R-1) = ∑ i, b i*x i) :
    (3-(∑ i, b i ^2))*R=3 := by
  have eq : ∑ i, b i*x i = (∑ i, b i^2)*R := by
    rw [sum_mul]
    apply sum_congr rfl
    intro i _
    rw [field]
    ring
  rw [eq] at readout
  linarith

theorem force_from_waves (C : ι → ι → ℝ) (w z x : ι → ℝ) (e : ι) (R : ℝ)
    (ortho : ∀ i j, ∑ r, C i r * C j r = if i=j then 1 else 0)
    (row : ∀ r, ∑ j, w j * C j r = (z r-1)*C e r) (diag : w e=0)
    (field : ∀ i, x i = w i * R) (readout : 3*(R-1) = ∑ i, w i*x i) :
    (3-(∑ r, C e r^2 * (z r-1)^2))*R=3 := by
  rw [(moments C w z e ortho row diag).2.2]
  exact static_response w x R field readout

theorem two_lines (x y t a b : ℝ) (e1 : (1-a)*(x+y)=b+t)
    (e2 : (1-a)*x*y=t*b) :
    b*(t-x)*(y-t)=a*t*x*y := by
  have e3 : b*(x+y)*t=(b+t)*x*y := by
    rw [← e1]
    linear_combination -(x+y)*e2
  linear_combination e3 + t*e2

theorem stable_bound (V R : ℝ) (nonneg : 0 ≤ V) (stable : V<3)
    (bridge : (3-V)*R=3) : 1 ≤ R := by
  apply le_of_mul_le_mul_left _ (show 0<3-V by linarith)
  linarith

theorem shear_mass (q g x : ℝ) :
    q^2 + 2*g*q*x+x^2=(q+g*x)^2+(1-g^2)*x^2 := by ring

theorem scalar (p t : ℝ) :
    p^2+4*p*t/3+t^2/3=(p+t)*(p+t/3) := by ring

theorem vector (p t : ℝ) : p^2+p*t=p*(p+t) := by ring

theorem trace (a b c d : ℝ) :
    a+b - 2*((a+b+c+d)/2) = -(c+d) := by ring

theorem oscillator (k Z : ℝ) (hk : 0 < k) (hz : 0 < Z) :
    k^4/(2*Z*k)=k^5*(1/(2*Z*k^2)) := by
  field_simp
  ring

theorem local_energy (t u : ℝ) (ht : t≠0) (hu : t^2*u=t) :
    t*u=1 := by
  apply mul_left_cancel₀ ht
  nlinarith

theorem no_filter (xx xy xz yy yz zz : ℝ)
    (tr : xx+yy+zz=0) (y : xy=0 ∧ yy=0 ∧ yz=0)
    (z : xz=0 ∧ yz=0 ∧ zz=0) : xx=0 := by linarith [y.2.1,z.2.2]

theorem quadrupole (x y : ℝ) :
    (1:ℝ)+1-1-1=0 ∧ x+(x+1)-x-(x+1)=0 ∧ y+(y+1)-(y+1)-y=0 := by
  constructor <;> [ring; constructor <;> ring]

theorem no_mass_hop (m x y : ℝ) (pos : 0 < m)
    (dip : m*x=m*y) : x=y := mul_left_cancel₀ (ne_of_gt pos) dip

theorem speed_force (a b : ℝ) :
    (5*a-3)/8-(5*b-3)/8 = -5*((-a/8)-(-b/8)) := by ring

theorem scales (w t q l : ℝ) :
    (2*w)*(t/2)=w*t ∧ (q/3)*(3*l)=q*l := by constructor <;> ring

theorem checkerboard (t a : ℝ) (ht : 0<t) (ha : 0<a) (hs : a*t<3) :
    3/(t*(3-a*t))=1/t+1/((12-t)+(3/a-12)) := by
  have h : 3-a*t ≠ 0 := by linarith
  have h' : 3/a-t ≠ 0 := by
    have : t < 3/a := by rw [lt_div_iff₀ ha]; nlinarith
    linarith
  rw [show 12-t+(3/a-12)=3/a-t by ring]
  field_simp

theorem improvement (u : ℝ) : 1/3+2*u/3-u^2=4/9-(u-1/3)^2 := by ring

theorem stable_rival (t : ℝ) (lo : 0≤t) (hi : t≤12) :
    8/3 ≤ 4-t/4*(1/3+2*(t/12)/3-(t/12)^2) := by
  rw [improvement]
  nlinarith [mul_nonneg lo (sq_nonneg (t/12 - 1/3))]

theorem corner :
    1+(12/4/3)*(1+12/12)^2/((4:ℝ)-12/4*(1/3+2*(12/12)/3-(12/12)^2))=2 ∧
    3*(1-1/(2:ℝ)) ≠ 12/16 := by
  norm_num

-- Coordinate matrix element of [H,{X,H}/2] with summed intermediate k.
theorem midpoint {α : Type} (s : Finset α) (w x : α → ℝ) (l r : ℝ) :
    ∑ i ∈ s, (w i*((x i+r)/2)-((l+x i)/2)*w i) =
      ((r-l)/2)*(∑ i ∈ s, w i) := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  ring

-- In a band eigenbasis the diagonal of [H,B] vanishes.
theorem velocity (energy speed improvement : ℝ)
    (positive : 0 < energy)
    (dipole : (energy*speed+speed*energy)/2+
      (energy*improvement-improvement*energy)=0) : speed=0 := by
  have h : energy*speed=0 := by linarith
  exact (mul_eq_zero.mp h).resolve_left (ne_of_gt positive)

theorem exchange (ma mb x y : ℝ) (ne : x ≠ y) :
    ma*x+mb*y=ma*y+mb*x ↔ ma=mb := by
  constructor
  · intro h
    have z : (ma-mb)*(x-y)=0 := by linarith
    exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (sub_ne_zero.mpr ne))
  · intro h
    rw [h]
    ring


theorem eta_bond (comm anti parity left right : ℝ)
    (identity : comm=anti*parity) (sector : parity*left=right) :
    left*comm-right*anti=0 := by rw [identity,← sector]; ring

theorem beltrami (x y a : ℝ) :
    x^2+y^2+2*a^2-(x+y)^2=((x-y)^2-(x+y)^2)/2+2*a^2 := by ring

theorem tt_sign (x a : ℝ) (nonzero : x≠0 ∨ a≠0) : 0 < 2*x^2+2*a^2 := by
  rcases nonzero with h|h <;> positivity

theorem compact_axial (J h k : ℝ) (p : 0<J*h) :
    (4*Real.sqrt (J*h)*k^2)^2=8*J*h*(2*k^4) := by
  rw [mul_pow, mul_pow, Real.sq_sqrt p.le]; ring

theorem trace_bracket (H P J q : ℝ) (eom : H=J*P) :
    q^2*H=q^2*J*P := by rw [eom]; ring

end Bridge
#print axioms Bridge.project
#print axioms Bridge.parseval
#print axioms Bridge.moments
#print axioms Bridge.static_response
#print axioms Bridge.force_from_waves
#print axioms Bridge.two_lines
#print axioms Bridge.stable_bound
#print axioms Bridge.shear_mass
#print axioms Bridge.scalar
#print axioms Bridge.vector
#print axioms Bridge.trace
#print axioms Bridge.oscillator
#print axioms Bridge.local_energy
#print axioms Bridge.no_filter
#print axioms Bridge.quadrupole
#print axioms Bridge.no_mass_hop
#print axioms Bridge.speed_force
#print axioms Bridge.scales
#print axioms Bridge.checkerboard
#print axioms Bridge.improvement
#print axioms Bridge.stable_rival
#print axioms Bridge.corner
#print axioms Bridge.midpoint
#print axioms Bridge.velocity
#print axioms Bridge.exchange
#print axioms Bridge.eta_bond
#print axioms Bridge.beltrami
#print axioms Bridge.tt_sign
#print axioms Bridge.compact_axial
#print axioms Bridge.trace_bracket
