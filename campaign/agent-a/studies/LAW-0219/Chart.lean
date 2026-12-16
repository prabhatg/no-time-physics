import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Finset
namespace Chart

theorem low : (∫ a : ℝ in (1:ℝ)..2, a^3) = 15/4 ∧
    (∫ a : ℝ in (1:ℝ)..2, a) = 3/2 := by
  constructor
  · rw [integral_pow]
    norm_num
  · rw [integral_id]
    norm_num

-- A=2/(ac); c-density after integrating the chord delta.
theorem jac (a b c A k : ℝ) (hc : 0<c) (hA : 0<A) (he : A*a*c=2) :
    a*b*c*(k/c^4)*(c/A) = k*A/4*b*a^3 := by
  have h : A^2*a^2*c^2=4 := by
    rw [← mul_pow, ← mul_pow, he]; norm_num
  field_simp
  linear_combination -a*b*k*c^2*h

theorem integralDensity (k A : ℝ) :
    (∫ b in (1:ℝ)..2, ∫ a in (1:ℝ)..2, (k*A/4*b)*a^3) =
      (k*A/4)*(15/4)*(3/2) := by
  simp_rw [intervalIntegral.integral_const_mul, low.1]
  rw [intervalIntegral.integral_mul_const, intervalIntegral.integral_const_mul, low.2]
  ring

theorem diagonal (l h : ℝ) (hl : 0<l) (hle : l≤h) :
    (∫ x in l..h, 1/x) = log h - log l := by
  rw [integral_one_div_of_pos hl (by linarith), Real.log_div (by linarith) hl.ne']

theorem cover (a A L : ℝ) (ha : 1 ≤ a) (ha' : a ≤ 2) (lo : 0<L)
    (hl : L ≤ A) (hi : A ≤ 1/2) :
    2 ≤ 2/(A*a) ∧ 2/(A*a) ≤ 2/L := by
  have p : 0<A*a := mul_pos (by linarith) (by linarith)
  constructor
  · rw [le_div_iff₀ p]
    nlinarith
  · exact div_le_div_of_nonneg_left (by norm_num) lo (by nlinarith)

-- A finite cutoff on the low side suppresses the eventual high-frequency response.
theorem edge (x : ℝ) (hx : 0≤x) :
    0 ≤ x^3*exp (-x) := by positivity

-- Group paths sharing a retained final site. Deterministic weights times Bernoulli bits.
theorem grouped {ι : Type} [DecidableEq ι] (s : Finset ι) (w p : ι → ℝ)
    (_hp : ∀ i ∈ s, 0 ≤ p i) :
    (∑ i ∈ s, ∑ j ∈ s, w i*w j *
      (if i=j then p i else p i*p j)) ≤
      (∑ i ∈ s, w i*p i)^2 + ∑ i ∈ s, (w i)^2*p i := by
  classical
  rw [sq, sum_mul_sum]
  rw [← sum_add_distrib]
  refine sum_le_sum (fun i hi => ?_)
  rw [← sum_ite_eq_of_mem s i (fun _ => (w i)^2*p i) hi, ← sum_add_distrib]
  refine sum_le_sum (fun j hj => ?_)
  by_cases he : i=j
  · subst j
    simp
    nlinarith [sq_nonneg (w i*p i)]
  · simp [he]
    exact le_of_eq (by ring)

-- Frame of incoming ray k=(1,0,0,1), little group coordinate z.
theorem shear (d x y u v : ℝ) :
    (d/2*(1+(x+u)^2+(y+v)^2))^2 -
    (d/2*((x+u)^2+(y+v)^2-1))^2 -
    (d*(x+u))^2-(d*(y+v))^2 = 0 := by ring

theorem tile (s A x y t : ℝ) (hs : 0<s) (h : s/2<A) (ht : t≤4)
    (eq : t=A/4*(1+x^2+y^2)) :
    s*(x^2+y^2) ≤ 32 := by
  nlinarith [mul_pos (show 0<A-s/2 by linarith)
    (show 0<1+x^2+y^2 by positivity)]

#print axioms low
#print axioms jac
#print axioms integralDensity
#print axioms diagonal
#print axioms cover
#print axioms edge
#print axioms grouped
#print axioms shear
#print axioms tile
end Chart
