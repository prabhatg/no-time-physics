import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open MeasureTheory
namespace Orbit

-- The unit-velocity parameter u changes to measured depth m*u.
theorem jacobian (m u : ℝ) (hm : 0 < m) (_hu : 1 ≤ u) :
    Real.sqrt (u^2 - 1) / m = Real.sqrt ((m*u)^2 - m^2) / m^2 := by
  rw [show (m*u)^2-m^2 = m^2*(u^2-1) by ring, Real.sqrt_mul (sq_nonneg m),
    Real.sqrt_sq hm.le]
  field_simp
  ring

-- Integral verification of the factor from this rescaling on any finite test.
theorem stretch (H : ℝ → ℝ) (m a b : ℝ) (hm : 0 < m) :
    (∫ x in a..b, H (x*m) / m) = (∫ y in a*m..b*m, H y) / m^2 := by
  rw [intervalIntegral.integral_div, intervalIntegral.integral_comp_mul_right _ hm.ne']
  simp only [smul_eq_mul]
  field_simp
  exact Or.inl (pow_two _)

-- After cancelling 2πsqrt(time²-m²), 2=m²*8V*C₂ and C₂=πF/2.
theorem fix (V p C F : ℝ) (hv : 0<V) (hp : 0<p)
    (mass : 2=2*8*V*C) (ang : C=p*F/2) :
    C=1/(8*V) ∧ F=1/(4*p*V) ∧ C≠2/(8*V) := by
  constructor
  · rw [eq_div_iff (by positivity)]
    linarith
  constructor
  · rw [eq_div_iff (by positivity)]
    rw [ang] at mass
    linarith
  intro e
  rw [eq_div_iff (by positivity)] at e
  linarith

-- In the first-root transverse lattice, let x=norm²(v₂), y=v₁·v₂,
-- u=v₂·v₃, z=norm²(v₃), w=v₁·v₃. j1,j2,j3 are the integral lift heights.
theorem unfoldGram (x y u z w j1 j2 j3 : ℤ) :
    (x=2*j2 ∧ z=6*j3 ∧ y=j1 ∧ u=3*j2+j3 ∧ w=3*j1-1) ↔
    (x=2*j2 ∧ y=j1 ∧ z-6*u+9*x=0 ∧ w-3*y= -1 ∧
     j3=3*j2+(u-3*x)) := by omega

-- Densities after delta changes of variable.
theorem transfer (a b c d C : ℝ) (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d) :
    a^3 * (C/2) * (b*c)^4 * (2/a^2) * (b*c)⁻¹^2 * (2/(b*c)) = 2*C*(a*b*c) ∧
    a^3 * (C/2) * (b*c*d)^4 * (2/a^3) * (b*c*d)⁻¹^2 * (8/(b*c*d)^2) = 8*C := by
  constructor <;> field_simp <;> ring

theorem renormalize (D E K L : ℝ) (h : 0<D) (g : 0<E) (k : 0<K) :
    D * (K/(2*D)) = K/2 ∧
    (L/(2*E))/(K/(2*D)) = (L/E)/(K/D) ∧
    E * (K/D) * ((L/E)/(K/D)) = L := by
  constructor
  · field_simp
    ring
  constructor <;> field_simp <;> ring
#print axioms jacobian
#print axioms stretch
#print axioms fix
#print axioms unfoldGram
#print axioms transfer
#print axioms renormalize
end Orbit
