import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real Filter Topology
namespace Cone
-- Transport along the null chord, with z the squared transverse length.
theorem along (t g z : ℝ) :
    (∫ a in (0:ℝ)..1, t+g*z*a^2) = t+g*z/3 := by
  rw [intervalIntegral.integral_add intervalIntegrable_const
    (by apply Continuous.intervalIntegrable;fun_prop),
    intervalIntegral.integral_const, intervalIntegral.integral_const_mul, integral_pow]
  norm_num
  ring

theorem boundary (t g z : ℝ) (F : ℝ → ℝ)
    (h0 : F 0 = 0)
    (h : ∀ a ∈ Set.uIcc (0:ℝ) 1, HasDerivAt F (t+g*z*a^2) a) :
    F 1 = t+g*z/3 := by
  have p := intervalIntegral.integral_eq_sub_of_hasDerivAt h
    (by apply Continuous.intervalIntegrable; fun_prop)
  simpa only [along, h0, sub_zero] using p.symm

-- Average square transverse excursion at the actual intermediate vertex.
theorem split (z σ : ℝ) :
    z/4 + (σ*2+z)/4 *((∫ a in (-1:ℝ)..1, a^2)/2) = z/3+σ/6 := by
  rw [integral_pow]
  ring

-- Logarithmic derivative of the generating function. q=b coth(bs)-1/s.
theorem riccati (s b c : ℝ) (hs : s ≠ 0) :
    b^2-c^2+1/s^2 = b^2-(c-1/s)^2-2*(c-1/s)/s := by
  field_simp
  ring

theorem transport (s b t z q : ℝ) (hs : s ≠ 0) :
    s*(-q-t-z/4*(b^2-q^2-2*q/s)) + 2*z*(-q/4) +
      s*(t+b^2*z/4-4*((-q/4)+z*(-q/4)^2)) = 0 := by
  field_simp
  ring

-- Coefficient recurrence from the heat series to the characteristic wave equation.
theorem recurrence (n j : ℕ) (a r : ℝ)
    (h : ((n:ℝ)+2+2*j)*a + r = 0) :
    4*((n:ℝ)+1)*(n+2+2*j)*(-a/(4^(n+1)*(n+1).factorial)) -
      r/(4^n*n.factorial) = 0 := by
  rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_succ]
  have eq : r = -((n:ℝ)+2+2*j)*a := by linarith
  rw [eq]
  field_simp
  ring

theorem coefficient (g z t : ℝ) :
    8*(-t^2/8+g/6)+t*t-4*(g/3) = 0 ∧
    (t+g*z/3)+2*z*(g/3)=t+g*z := by
  constructor <;> ring

-- Exact integration of the additive pure-gauge term on a straight edge.
theorem gauge (f df : ℝ → ℝ)
    (h : ∀ x ∈ Set.uIcc (0:ℝ) 1, HasDerivAt f (df x) x)
    (i : IntervalIntegrable df MeasureTheory.volume 0 1) :
    (∫ x in (0:ℝ)..1, df x) = f 1-f 0 :=
  intervalIntegral.integral_eq_sub_of_hasDerivAt h i

variable {R : Type} [Ring R]
def partialInv (L E : R) (n : ℕ) : R :=
  L * ∑ j ∈ Finset.range (n+1), (-E)^j

theorem residual (D L E : R) (h : D*L=1+E) (n : ℕ) :
    D * partialInv L E n = 1 - (-E)^(n+1) := by
  unfold partialInv
  rw [←mul_assoc,h]
  induction n with
  | zero => simp [sub_eq_add_neg]
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih, pow_succ' (-E) (n+1),
        add_mul, one_mul, neg_mul, sub_neg_eq_add, ←add_assoc, sub_add_cancel]

#print axioms along
#print axioms boundary
#print axioms split
#print axioms riccati
#print axioms transport
#print axioms recurrence
#print axioms coefficient
#print axioms gauge
#print axioms residual
end Cone
