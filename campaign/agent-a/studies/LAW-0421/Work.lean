import Mathlib
open MeasureTheory
namespace L421

def charge (g h b m e H B M E : ℝ) :=
  g + (h-g)*H + (b-g)*B + (m-g)*M + e*E

-- Product/chain rule after expanding the mass in dimensionless arguments.
theorem chargeRule (g h b m e H B M E : ℝ) :
    (1-H-B-M)*g + H*h+B*b+M*m+E*e = charge g h b m e H B M E := by
  unfold charge
  ring

theorem trace (d H B M E : ℝ) : charge d d d d 0 H B M E = d := by
  simp [charge]

theorem gap (d u v : ℝ) (h : u ≠ v) : (d*u-d*v)/(u-v) = d := by
  apply (div_eq_iff (sub_ne_zero.mpr h)).mpr
  ring

theorem blind (d c u v : ℝ) :
    (d*u+c)-(d*v+c)=d*(u-v) := by ring

theorem converseGap (d p q u v : ℝ) (h : p-q=d*(u-v)) :
    p-d*u=q-d*v := by linarith

theorem contrast (d x y s : ℝ) :
    (d*s)*(d*x-d*y)=d^2*s*(x-y) := by ring

theorem neutral (z : ℝ) :
    -(0.000275:ℝ) + (0.000275/0.0017)*(0.0017*(1-2*z)) + 0.00055*z = 0 := by ring

theorem mixed (u v C : ℝ) :
    -C*u*u - (-C*u*v) - (-C*v*u) + (-C*v*v) = -C*(u-v)^2 := by ring

-- K0-weighted integrands, with angular and dimensional factors absorbed.
-- A,B denote the local and projected terms. Their moments are inputs.
theorem transfer (A B : ℝ → ℝ) (hA : Integrable A) (hB : Integrable B)
    (F R p a : ℝ) (ha : (∫ x, A x) = F) (hb : (∫ x, B x) = p*R) :
    (∫ x, a*(A x-B x)) = a*(F-p*R) := by
  rw [integral_const_mul, integral_sub hA hB, ha, hb]

theorem si (G M c h r D I : ℝ) (hc : c ≠ 0) (hh : h ≠ 0) (hr : r ≠ 0)
    (hl : I = Real.pi * (h*G/c^5) * c / r * D) :
    M*c^4/(Real.pi*h*r)*I = G*M/r^2*D := by
  rw [hl]
  have hp := Real.pi_ne_zero
  field_simp
  <;> ring

theorem massless (a r k : ℝ) : a/r^2*k-4*(a/(2*r)^2*k)=0 := by
  by_cases hr : r = 0
  · simp [hr]
  · field_simp
    <;> ring

theorem endpoint (a t : ℝ) (ha : 0 ≤ a) (ht : t < 2) :
    2*a/(1+a) ≤ t ↔ a ≤ t/(2-t) := by
  rw [div_le_iff₀ (by linarith : 0 < 1+a), le_div_iff₀ (by linarith : 0 < 2-t)]
  constructor <;> intro h <;> nlinarith

end L421
#print axioms L421.chargeRule
#print axioms L421.trace
#print axioms L421.gap
#print axioms L421.blind
#print axioms L421.converseGap
#print axioms L421.contrast
#print axioms L421.neutral
#print axioms L421.mixed
#print axioms L421.transfer
#print axioms L421.si
#print axioms L421.massless
#print axioms L421.endpoint
