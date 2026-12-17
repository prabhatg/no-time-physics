import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
namespace Swap
open Real MeasureTheory
-- One real port g at both ends. Propagation fixes w g², independently of reciprocity.
theorem same (w : ℝ) (hw : 0<w) :
    let g := 1/√w
    w*g*g = 1 := by
  dsimp
  have q := Real.sqrt_pos.mpr hw
  field_simp
theorem extra (w g : ℝ) (law : w*g*g = 1) (hp : 0<w) (id : g*g=w) : w=1 := by
  rw [mul_assoc, id] at law
  nlinarith
theorem tilt (r t : ℝ) (h : r < 1) (ht : 0≤t) :
    0 < 1+t-r ∧ (1+t-r=1 ↔ t=r) := by
  refine ⟨by linarith, ?_⟩
  constructor <;> intro e <;> linarith

-- Both theories solve the same port equation after eliminating the matter response.
theorem coupled (x light heavy bare drive : ℝ) :
    (bare*x-4*(1/2)*(light*((1/2)*x))-heavy*x=drive) ↔
    (bare*x-light*x-4*(1/2)*(heavy*((1/2)*x))=drive) := by
  constructor <;> intro h <;> linarith
theorem weak : 4/(1/4:ℝ)^2+1=65 ∧ 1/(1/4:ℝ)^2+4=20 := by norm_num

-- One scalar port on two equal mass coordinates cannot be cyclic.
theorem orthogonal (a b : ℝ) (h : 0<a^2+b^2) :
    ∃ u v : ℝ, 0<u^2+v^2 ∧ ∀ f : ℝ, u*(f*a)+v*(f*b)=0 := by
  refine ⟨-b,a,by nlinarith,?_⟩
  intro f
  ring

-- Monotone proper-time loop: integrate the pointwise comparison on a finite band.
theorem curvature (t r s : ℝ) (ht : t≤1) (hr : r≤1) (hs : 0<s) :
    (t-r)*(exp (-s*t)-exp (-s*r)) ≤ -(s*exp (-s))*(t-r)^2 := by
  have b : ∀ u v : ℝ, u≤v → v≤1 →
      s*(v-u)*exp (-s) ≤ exp (-s*u)-exp (-s*v) := by
    intro u v huv hv
    have p := mul_le_mul_of_nonneg_left
      (exp_le_exp.mpr (show -s ≤ -s*v by nlinarith))
      (show 0≤s*(v-u) by nlinarith)
    have e := mul_le_mul_of_nonneg_right (add_one_le_exp (s*(v-u))) (exp_pos (-s*v)).le
    rw [← exp_add, show s*(v-u)+ -s*v= -s*u by ring] at e
    linarith
  rcases le_total t r with a|a
  · nlinarith [mul_le_mul_of_nonneg_left (b t r a hr) (sub_nonneg.mpr a)]
  · nlinarith [mul_le_mul_of_nonneg_left (b r t a ht) (sub_nonneg.mpr a)]

theorem integrate (μ : Measure ℝ) (r s : ℝ) (hr : r≤1) (hs : 0<s)
    (ht : ∀ᵐ t ∂μ, t≤1)
    (i : Integrable (fun t => (t-r)*(exp (-s*t)-exp (-s*r))) μ)
    (v : Integrable (fun t => (t-r)^2) μ) :
    (∫ t, (t-r)*(exp (-s*t)-exp (-s*r)) ∂μ) ≤
      -(s*exp (-s))*(∫ t, (t-r)^2 ∂μ) := by
  rw [← integral_const_mul]
  exact integral_mono_ae i (v.const_mul _) (ht.mono (fun t h => curvature t r s h hr hs))

-- A local antisymmetric commutator admits a positive covariance with diagonal noise.
theorem gram (d x y : ℝ) :
    0 ≤ (x - d*y)^2 ∧ 0 ≤ x^2-2*d*x*y+d^2*y^2 := by
  constructor <;> nlinarith [sq_nonneg (x-d*y)]
#print axioms same
#print axioms extra
#print axioms tilt
#print axioms coupled
#print axioms weak
#print axioms orthogonal
#print axioms curvature
#print axioms integrate
#print axioms gram
end Swap
