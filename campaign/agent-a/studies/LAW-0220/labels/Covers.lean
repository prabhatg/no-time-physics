import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Finset MeasureTheory
namespace Covers

-- Recovery with an additive squared-interval tolerance.
theorem nullBit (H A x : ℝ) (hH : 0 < H)
    (gap : A = 0 ∨ 2 ≤ A*H^2)
    (obs : |x-A| < 1/H^2) : x < 1/H^2 ↔ A=0 := by
  obtain ⟨l,u⟩ := abs_lt.mp obs
  constructor
  · intro eq
    rcases gap with h|h
    · exact h
    · have hh : 2/H^2 ≤ A := (div_le_iff₀ (by positivity)).mpr h
      exfalso; linarith [show 2/H^2 = 2*(1/H^2) by ring]
  · intro h; linarith

theorem nearest (a b j k : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hj : 1 ≤ j) (hk : 1 ≤ k) : j + k ≤ a*j+b*k := by
  nlinarith

-- Uniform lower bound rescued by low and high saturated pairs.
theorem rescue (p r : ℝ) (loss : 1-p ≤ 2*r) (bound : r ≤ 9/100) :
    41/50 ≤ p := by linarith

-- Scaling of the two sheets, and the inverse Jacobian for the second
-- effective height v when A=2k/(tv).
theorem jac (t v A k : ℝ) (ha : 0<A) (hv : 0<v)
    (hk : 0<k) (link : A*t*v=2*k) :
    t*v*(v/A)/v^4 = A*t^3/(4*k^2) := by
  have h : A^2*t^2*v^2=4*k^2 := by
    rw [← mul_pow, ← mul_pow, link]; ring
  field_simp
  ring_nf at *
  nlinarith [congrArg (fun x : ℝ => x*t*v^2) h]

-- Cauchy on all permitted paths in one realization.
theorem multiplicity {ι : Type} (s : Finset ι) (w : ι → ℝ) :
    (∑ i ∈ s, w i)^2 ≤ (s.card:ℝ) * ∑ i ∈ s, w i ^ 2 := by
  simpa using sum_mul_sq_le_sq_mul_sq s (fun _ => (1:ℝ)) w

-- d is the matrix of the raw second moments of occupancy indicators.
theorem offdiag {ι : Type} (s : Finset ι) (d : ι → ι → ℝ) (p : ι → ℝ)
    (h : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → d i j = p i * p j)
    (h1 : ∀ i ∈ s, d i i ≤ p i) :
    (∑ i ∈ s, ∑ j ∈ s, d i j) ≤ (∑ i ∈ s, p i)^2 + ∑ i ∈ s, p i := by
  classical
  rw [sq,sum_mul_sum,←sum_add_distrib]
  refine sum_le_sum (fun i hi => ?_)
  have aux : (∑ j ∈ s, if i=j then p i else (0:ℝ)) = p i := by simp [hi]
  calc
    _ ≤ ∑ j ∈ s, (p i*p j + if i=j then p i else 0) := by
      refine sum_le_sum (fun j hj => ?_)
      by_cases e : i=j
      · subst j
        simp only [if_true]
        nlinarith [h1 i hi, sq_nonneg (p i)]
      · simp [e,h i hi j hj e]
    _ = _ := by rw [sum_add_distrib,aux]

variable {Ω : Type*} [MeasurableSpace Ω]
theorem reciprocal (μ : Measure Ω) (f g h : Ω → ℝ) (c : ℝ)
    (hc : 0<c)
    (hf : ∀ t, 0 < h t ∧ c*h t ≤ f t) (hw : ∀ t, f t*g t=1)
    (hi : Integrable (fun t => f t*g t^2) μ)
    (hb : Integrable (fun t => 1/(c*h t)) μ) :
    (∫ t, f t*g t^2 ∂μ) ≤ ∫ t, 1/(c*h t) ∂μ := by
  refine integral_mono hi hb (fun t => ?_)
  obtain ⟨hh,hu⟩ := hf t
  have hp : 0 < f t := lt_of_lt_of_le (by positivity) hu
  have eg : g t = 1/f t := by
    rw [eq_div_iff hp.ne',mul_comm]; exact hw t
  rw [eg]
  have e : f t*(1/f t)^2 = 1/f t := by field_simp; ring
  rw [e]
  exact one_div_le_one_div_of_le (by positivity) hu


-- Two boundaries with uncertainty strips of combined length ≤ 4e.
theorem leak (L e err : ℝ) (hl : 0 < L) (_size : 0 ≤ e)
    (he : 1048576*e ≤ L)
    (mass : err*L ≤ 4*e*2*11*L) : err ≤ L/64/100 := by
  apply le_of_mul_le_mul_right _ hl
  have := mul_le_mul_of_nonneg_right he hl.le
  nlinarith

#print axioms leak
#print axioms nullBit
#print axioms nearest
#print axioms rescue
#print axioms jac
#print axioms multiplicity
#print axioms offdiag
#print axioms reciprocal
end Covers
