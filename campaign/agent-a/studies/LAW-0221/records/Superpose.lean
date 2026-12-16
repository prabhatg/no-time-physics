import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open MeasureTheory Topology Filter
namespace Superpose
variable {Ω : Type*} [MeasurableSpace Ω]

-- Finite-layer centered mixtures have additive variance when the next
-- centered layer has zero integrated product with the partial sum.
theorem step (μ : Measure Ω) (f g : Ω → ℝ)
    (ff : Integrable (fun x => (f x)^2) μ)
    (gg : Integrable (fun x => (g x)^2) μ)
    (fg : Integrable (fun x => f x*g x) μ)
    (ortho : (∫ x, f x*g x ∂μ)=0) :
    (∫ x, (f x+g x)^2 ∂μ) = (∫ x, (f x)^2 ∂μ)+(∫ x, (g x)^2 ∂μ) := by
  simp_rw [show ∀ x, (f x+g x)^2=(f x)^2+(g x)^2+2*(f x*g x) from fun x => by ring]
  have h1 : Integrable (fun x => (f x)^2+(g x)^2) μ := ff.add gg
  have h2 : Integrable (fun x => 2*(f x*g x)) μ := fg.const_mul 2
  rw [integral_add h1 h2, integral_add ff gg, integral_const_mul,ortho]
  ring

-- Countably many charts. f n is a centered partial count divided by
-- a fixed normalization. F is its a.e. limit. No uniform integrability needed.
theorem countable (μ : Measure Ω) (f : ℕ → Ω → ℝ) (F : Ω → ℝ) (K : ℝ)
    (fm : ∀ n, Measurable (f n))
    (conv : ∀ᵐ x ∂μ, Tendsto (fun n => f n x) atTop (𝓝 (F x)))
    (fi : ∀ n, Integrable (fun x => (f n x)^2) μ)
    (bound : ∀ n, (∫ x, (f n x)^2 ∂μ) ≤ K) :
    (∫⁻ x, ENNReal.ofReal ((F x)^2) ∂μ) ≤ ENNReal.ofReal K := by
  let g : ℕ → Ω → ENNReal := fun n x => ENNReal.ofReal ((f n x)^2)
  have fat := lintegral_liminf_le (μ:=μ) (f:=g)
    (fun n => ((fm n).pow_const 2).ennreal_ofReal)
  have h : (∫⁻ x, ENNReal.ofReal ((F x)^2) ∂μ) =
    ∫⁻ x, liminf (fun n => g n x) atTop ∂μ := by
    apply lintegral_congr_ae
    filter_upwards [conv] with x hx
    exact (ENNReal.tendsto_ofReal (hx.pow 2)).liminf_eq.symm
  rw [h]
  apply fat.trans
  have l : ∀ n, (∫⁻ x, g n x ∂μ) ≤ ENNReal.ofReal K := by
    intro n
    unfold g
    rw [← ofReal_integral_eq_lintegral_ofReal (fi n)
      (Eventually.of_forall (fun x => sq_nonneg (f n x)))]
    exact ENNReal.ofReal_le_ofReal (bound n)
  exact (liminf_le_liminf (Eventually.of_forall l) (f:=atTop)
    (v:=fun (_ : ℕ) => ENNReal.ofReal K)).trans_eq (liminf_const _)

-- Every tag pair is rounded to two corners. A valid inner interval
-- exists when there is a positive margin on the causal boundary.
theorem offset (t r a b : ℝ) (h : 0≤r) (h' : r≤t) (cap : t≤5/4)
    (ha : |a|≤5/10^8) (hb : |b|≤2/10^8) :
    |((t+a)^2-(r+b)^2)-(t^2-r^2)|≤18/10^8 := by
  rw [abs_le] at ha hb ⊢
  constructor <;> nlinarith [sq_nonneg a,sq_nonneg b,
    mul_nonneg (show 0≤t by linarith) (sub_nonneg.mpr ha.2),
    mul_nonneg (show 0≤t by linarith) (sub_nonneg.mpr ha.1),
    mul_nonneg h (sub_nonneg.mpr hb.2),mul_nonneg h (sub_nonneg.mpr hb.1)]

theorem witness (p : ℝ) (n : ℕ) (hp : p≤1) :
    (1-p)^n ≤ Real.exp (-(n:ℝ)*p) := by
  rw [show -(n:ℝ)*p=(n:ℝ)*(-p) by ring,Real.exp_nat_mul]
  exact pow_le_pow_left₀ (sub_nonneg.mpr hp)
    (by linarith [Real.add_one_le_exp (-p)]) n

-- Special conformal transformations preserve the ambient quadratic form.
theorem shear (B C u z s : ℝ) :
    2*(B+2*s*u-2*s^2*C)*C+(u-2*s*C)^2-z=2*B*C+u^2-z := by ring

theorem support (D M b : ℝ) (hb : 1≤b) (h : b*M≤2)
    (lo : 1≤D) (hi : D≤M) : 1≤b*D ∧ b*D≤2 := by
  constructor <;> nlinarith

-- Time and length formulas reuse the parent projection but never share counts.
theorem time (V A B : ℝ) (v : 0<V) (h : 0<B) :
    V*A^4/(V*B^4)=(A/B)^4 := by
  field_simp
  ring

theorem midpoint (x y a b T : ℝ) (h : 0<T) (k : 0<a+b) :
    (2*(x/T)^2+2*(y/T)^2-((x-y)/T)^2)/(a/T+b/T)^2=((x+y)/(a+b))^2 := by
  rw [← add_div]
  field_simp
  ring

theorem velocity (x y a b T : ℝ) (h : 0<T) (k : a≠b) :
    let A := a^2-x^2
    let B := b^2-y^2
    let C := (T-a)^2-x^2
    let D := (T-b)^2-y^2
    1-4*T^2*((a-b)^2-(x-y)^2)/(A-B+D-C)^2=((x-y)/(a-b))^2 := by
  dsimp
  rw [show a^2-x^2-(b^2-y^2)+((T-b)^2-y^2)-((T-a)^2-x^2)=2*T*(a-b) by ring]
  have w := sub_ne_zero.mpr k
  field_simp
  ring

#print axioms step
#print axioms countable
#print axioms offset
#print axioms witness
#print axioms shear
#print axioms support
#print axioms time
#print axioms midpoint
#print axioms velocity
end Superpose
