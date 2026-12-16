import Mathlib.Probability.Integration
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open MeasureTheory ProbabilityTheory
noncomputable section
namespace Instrument
variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω)
def cov (f g : Ω → ℝ) : ℝ :=
    (∫ w, f w * g w ∂μ) - (∫ w, f w ∂μ) * (∫ w, g w ∂μ)

theorem instrument (P V H H₀ Z : Ω → ℝ) (K : ℝ)
    (independent : IndepFun H₀ Z μ) (exclusion : H=H₀)
    (eq : ∀ w, P w = K * (V w + H w))
    (v : Integrable V μ) (h : Integrable H μ) (z : Integrable Z μ)
    (a : Integrable (fun w => V w * Z w) μ)
    (b : Integrable (fun w => H w * Z w) μ)
    (relevance : cov μ V Z ≠ 0) : cov μ P Z / cov μ V Z = K := by
  subst H₀
  apply (div_eq_iff relevance).mpr
  have fact : (∫ w, H w * Z w ∂μ) = (∫ w, H w ∂μ) * (∫ w, Z w ∂μ) :=
    independent.integral_mul_of_integrable h z
  have e : (fun w => P w * Z w) = fun w => K * (V w * Z w + H w * Z w) := by
    funext w
    rw [eq]; ring
  unfold cov
  rw [e,integral_const_mul,integral_add a b,fact]
  have l : P = fun w => K*(V w + H w) := funext eq
  rw [l,integral_const_mul,integral_add v h]
  ring

theorem bias (k f d p v : ℝ) (nz : v≠0) (e : p=k*(v+f*v+d)) :
    p/v=k*(1+f+d/v) := by rw [e]; field_simp; ring_nf; simp

theorem nullFisher {ι : Type} (I : Finset ι) (p : ℝ → ι → ℝ) (h : ∀ a b i, p a i=p b i)
    (x : ℝ) :
    ∑ i ∈ I, p x i * (deriv (fun a => Real.log (p a i)) x)^2 = 0 := by
  apply Finset.sum_eq_zero
  intro i _
  have g : (fun a => Real.log (p a i)) = fun _ : ℝ => Real.log (p x i) := by
    funext a; rw [h a x i]
  rw [g]; simp

theorem odds (a b l : ℝ) (p : l≠0) : (a*l)/(b*l)=a/b := by
  exact mul_div_mul_right a b p

def proj2 (x : ℝ) := 6*x*(1-x)*((x^4+(1-x)^4)/15+x^2*(1-x)^2/45)
theorem zeta : (∫ x in (0:ℝ)..1, proj2 x) - (1/10)^2 = 1/100 := by
  let A := fun z : ℝ => 2/5*(z^6/6-z^7/7-((1-z)^6/6-(1-z)^7/7))+
    2/15*(z^4/4-3*z^5/5+z^6/2-z^7/7)
  have e : (∫ x in (0:ℝ)..1, proj2 x) = A 1-A 0 := by
    apply intervalIntegral.integral_eq_sub_of_hasDerivAt
    · intro t _
      have d := hasDerivAt_id' t
      have c := d.const_sub 1
      convert (((((d.pow 6).div_const 6).sub ((d.pow 7).div_const 7) |>.sub
          (((c.pow 6).div_const 6).sub ((c.pow 7).div_const 7))).const_mul (2/5)).add
        ((((((d.pow 4).div_const 4).sub (((d.pow 5).const_mul 3).div_const 5)).add
        ((d.pow 6).div_const 2)).sub ((d.pow 7).div_const 7)).const_mul (2/15))) using 1
      unfold proj2
      ring
    · apply ContinuousOn.intervalIntegrable
      unfold proj2
      fun_prop
  rw [e]
  unfold A
  norm_num

#print axioms instrument
#print axioms bias
#print axioms nullFisher
#print axioms odds
#print axioms zeta
end Instrument
