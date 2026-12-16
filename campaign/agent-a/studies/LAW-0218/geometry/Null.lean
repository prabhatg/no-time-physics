import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
open MeasureTheory Filter Topology
namespace Carriers

-- Adjoint action on stabilizers in eigenbases. Common entries are the
-- two null rotations, boost, transverse rotation, and null translation.
def lineJac (r : ℝ) := (Matrix.diagonal (fun i : Fin 5 =>
    if i.val = 2 ∨ i.val = 3 then 1 else r)).det

def planeJac (r : ℝ) := (Matrix.diagonal (fun i : Fin 7 =>
    if i.val < 2 ∨ i.val = 4 then r else 1)).det

noncomputable def totalJac (r : ℝ) := (Matrix.diagonal (fun i : Fin 10 =>
    if i.val < 3 then r else if i.val < 6 then r⁻¹ else 1)).det

theorem weights (r : ℝ) (h : 1 < r) :
    lineJac r = r^3 ∧ planeJac r = r^3 ∧ totalJac r = 1 := by
  have h0 : r ≠ 0 := by linarith
  unfold lineJac planeJac totalJac
  norm_num [Matrix.det_diagonal, Fin.prod_univ_succ]
  field_simp
  ring

theorem modular (r : ℝ) (h : 1 < r) :
    lineJac r ≠ totalJac r ∧ planeJac r ≠ totalJac r := by
  obtain ⟨a,b,c⟩ := weights r h
  rw [a,b,c]
  have hh : 1 < r^3 := one_lt_pow₀ h (by decide)
  exact ⟨ne_of_gt hh, ne_of_gt hh⟩

-- Light coordinate chart. The b offset for a hyperplane and the B
-- offset for a line obey the same rule under the boost.
def plane (u v x y a b : ℝ) := v+(a^2+b^2)*u-2*(a*x+b*y)
theorem action (u v x y a b r : ℝ) (hr : r ≠ 0) :
    plane (r*u) (v/r) x y (a/r) (b/r) = plane u v x y a b /r ∧
    (v+(a^2+b^2)*u)/r = v/r+((a/r)^2+(b/r)^2)*(r*u) ∧
    x+a*u = x+(a/r)*(r*u) := by
  unfold plane
  constructor
  · field_simp
    ring
  constructor <;> field_simp <;> ring

theorem marked (r e : ℝ) (h : r ≠ 0) :
    (r*e)^2 * r * (r⁻¹)^3 = e^2 := by
  field_simp
  ring

-- Local finiteness in a common compact implies the indicators of
-- these disjoint-patch hits vanish pointwise, even with infinite mean.
variable {Ω : Type*} [MeasurableSpace Ω]
theorem void (μ : Measure Ω) [IsFiniteMeasure μ]
    (U : ℕ → Set Ω) (m : ∀ n, MeasurableSet (U n))
    (finite : ∀ᵐ x ∂μ, {n | x ∈ U n}.Finite)
    (same : ∀ n, μ (U n) = μ (U 0)) : μ (U 0) = 0 := by
  classical
  let F := fun (n : ℕ) (x : Ω) => if x ∈ U n then (1:ℝ) else 0
  have lim : Tendsto (fun n => ∫ x, F n x ∂μ) atTop (𝓝 0) := by
    have h : (0:ℝ) = ∫ _ : Ω, (0:ℝ) ∂μ := by simp
    conv_rhs => rw [h]
    refine tendsto_integral_of_dominated_convergence (F:=F) (fun _ => (1:ℝ))
      ?_ (integrable_const (μ:=μ) (1:ℝ)) ?_ ?_
    · intro n
      exact (Measurable.ite (m n) measurable_const measurable_const).aestronglyMeasurable
    · intro n
      filter_upwards with x
      dsimp [F]
      split <;> simp
    filter_upwards [finite] with x hx
    obtain ⟨k,hk⟩ := hx.bddAbove
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_gt_atTop k] with n hn
    exact (if_neg (show x ∉ U n from fun h => (not_le.mpr hn) (hk h))).symm
  have eq : ∀ n, (∫ x, F n x ∂μ) = (μ (U 0)).toReal := by
    intro n
    have E : F n = (U n).indicator (fun _ => (1:ℝ)) := by
      funext x
      simp [F, Set.indicator]
    rw [E, integral_indicator (m n), setIntegral_const]
    simp [Measure.real, same n]
  simp_rw [eq] at lim
  have z := tendsto_nhds_unique tendsto_const_nhds lim
  exact (ENNReal.toReal_eq_zero_iff _).mp z |>.resolve_right (measure_ne_top μ _)

#print axioms weights
#print axioms modular
#print axioms action
#print axioms marked
#print axioms void
end Carriers

namespace Carriers

-- Slice length L and null time component p. The radial line intensity
-- is p^2 dp times the angular and transverse measure.
theorem sliceMean (L : ℝ) :
    (∫ p : ℝ in (0:ℝ)..L, L*p-p^2) = L^3/6 := by
  have i : IntervalIntegrable (fun x : ℝ => x) volume 0 L := (continuous_id : Continuous (fun x : ℝ => x)).intervalIntegrable 0 L
  have j : IntervalIntegrable (fun x : ℝ => x^2) volume 0 L := (continuous_id.pow 2 : Continuous (fun x : ℝ => x^2)).intervalIntegrable 0 L
  rw [intervalIntegral.integral_sub (i.const_mul L) j, intervalIntegral.integral_const_mul,
    integral_id, integral_pow]
  norm_num
  ring

theorem sliceSecond (L : ℝ) :
    (∫ p : ℝ in (0:ℝ)..L, L^2-2*L*p+p^2) = L^3/3 := by
  have i : IntervalIntegrable (fun x : ℝ => x) volume 0 L := (continuous_id : Continuous (fun x : ℝ => x)).intervalIntegrable 0 L
  have j : IntervalIntegrable (fun x : ℝ => x^2) volume 0 L := (continuous_id.pow 2 : Continuous (fun x : ℝ => x^2)).intervalIntegrable 0 L
  have k : IntervalIntegrable (fun _ : ℝ => L^2) volume 0 L := intervalIntegrable_const
  rw [intervalIntegral.integral_add (k.sub (i.const_mul _)) j, intervalIntegral.integral_sub k
    (i.const_mul _), intervalIntegral.integral_const_mul, integral_id, integral_pow,
    intervalIntegral.integral_const]
  norm_num
  ring

theorem sliceTail (L t : ℝ) :
    (∫ p : ℝ in (0:ℝ)..(L/(1+t)), p^2) = (L^3/3)/(1+t)^3 := by
  rw [integral_pow]
  norm_num
  rw [div_pow]
  ring

theorem target (p L t : ℝ) (hp : 0 < p) (ht : 0 ≤ t) :
    t < L/p-1 ↔ p < L/(1+t) := by
  rw [lt_sub_iff_add_lt, lt_div_iff₀ hp, lt_div_iff₀ (show 0<1+t by linarith)]
  constructor <;> intro h <;> linarith
#print axioms sliceMean
#print axioms sliceSecond
#print axioms sliceTail
#print axioms target
end Carriers
