import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Gauge
open Finset
variable {G : Type} [Group G]
def path (a b : G) := b*a
def loop (a b c d : G) := (path a b)⁻¹ * path c d
theorem transform (a b c d i j k l : G) :
    loop (j*a*i⁻¹) (l*b*j⁻¹) (k*c*i⁻¹) (l*d*k⁻¹) = i*loop a b c d*i⁻¹ := by
  unfold loop path
  simp [mul_assoc, mul_inv_rev]
theorem plaquette (f : G → ℝ) (h : ∀ x y, f (x*y*x⁻¹) = f y) (a b c d i j k l : G) :
    1 - f (loop (j*a*i⁻¹) (l*b*j⁻¹) (k*c*i⁻¹) (l*d*k⁻¹)) = 1 - f (loop a b c d) := by
  rw [transform, h]
theorem dressed (u i j : G) : (j*u*i⁻¹)⁻¹ * (j*u*i⁻¹) = 1 := inv_mul_cancel _
theorem axial (b c d : G) : (d*c*b)*c⁻¹ = d*(c*b*c⁻¹) := by simp [mul_assoc]
theorem chain (a b c : G) : (c*b⁻¹)*(b*a⁻¹) = c*a⁻¹ := by simp [mul_assoc]
theorem strictMoment :
    ((2*(1/2:ℝ)*(1/12)+2*(1/6)^2)/4)*24/2 = 5/12 := by norm_num
theorem strictScale (w logμ err : ℝ) (p : 0 < logμ)
    (h : |w - 24*logμ| ≤ err) :
    |5/288 * w / logμ - 5/12| ≤ 5/288 * err/logμ := by
  have r : 5/288 * w / logμ - 5/12 = (5/288 * (w - 24*logμ))/logμ := by
    field_simp
    ring
  rw [r, abs_div, abs_of_pos p, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<5/288)]
  exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left h (by norm_num)) p.le
theorem arm (a : ℝ) (h : 0 ≤ 1-2*a^2) : a^2 ≤ 1/2 := by linarith
theorem equality (a x u v : ℝ) (s : 2*a^2=1)
    (h : |x-a^2*(u+v)| ≤ 1-2*a^2) : x=(u+v)/2 := by
  rw [s, sub_self, abs_nonpos_iff] at h
  linear_combination h + (u+v)/2*s
theorem intensity (w : ℝ) : (3+3+2*(3*w))/4/3 = (1+w)/2 := by ring
theorem twoLayer (b k w : ℝ) (p : 0<k)
    (h : 0 ≤ 2*k*b-2*k^2*w) : k*w ≤ b := by
  apply le_of_mul_le_mul_left _ p
  nlinarith
theorem noContact (b k w : ℝ) (p : 0<w) (u : 0<k) (h : b/w<k) :
    2*k*b-2*k^2*w < 0 := by
  have j := (div_lt_iff₀ p).mp h
  nlinarith [mul_lt_mul_of_pos_left j u]
theorem meanGap (q v : ℝ) :
    1-(9*(q^2+v)-1)/8 = 9/4*(1-q)-9/8*(1-q)^2-9/8*v := by ring
theorem ceiling (q v : ℝ) (p : 0≤v) (u : q≠1) :
    1-(9*(q^2+v)-1)/8 < 9/4*(1-q) := by
  rw [meanGap]
  nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm u))]
theorem sextet (a b q : ℝ) :
    6*(1-(9*(a-b)-3*q)/6) = 8*(1-(9*(a+b)-1)/8)-3*(1-q)+18*b := by ring
theorem countTag (p m q y : ℝ) : p*(m*q*y-m*y) = -p*(m*(1-q))*y := by ring
theorem lengthCancel (p m n : ℝ) (h : p≠0) : p*m/(p*n) = m/n := by
  exact mul_div_mul_left m n h
theorem spectralGap (x y δ : ℝ) (a : x ≤ δ) (b : 1-δ ≤ y) :
    1-2*δ ≤ y-x := by linarith
theorem factorBound (q r : ℝ) (p : q ≤ 1) (h : 1 ≤ r) :
    q ≤ q + (1-q)/r ∧ q+(1-q)/r ≤ 1 := by
  have s : 0 < r := by linarith
  constructor
  · exact le_add_of_nonneg_right (div_nonneg (by linarith) s.le)
  · rw [← le_sub_iff_add_le']
    apply (div_le_iff₀ s).mpr
    nlinarith
-- The real and imaginary components of the contracted vector are x,y.
theorem positive {H V : Type} [Fintype H] [Fintype V] (x y : H → V → ℝ) :
    0 ≤ ∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k) := by
  have h : (∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k)) =
      ∑ k, ((∑ i, x i k)^2+(∑ j, y j k)^2) := by
    simp only [pow_two, sum_add_distrib, sum_mul, mul_sum]
    congr 1
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, x i k * x j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, y i k * y j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
  rw [h]
  exact sum_nonneg (fun _ _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
#print axioms transform
#print axioms plaquette
#print axioms dressed
#print axioms axial
#print axioms chain
#print axioms strictMoment
#print axioms strictScale
#print axioms arm
#print axioms equality
#print axioms intensity
#print axioms twoLayer
#print axioms noContact
#print axioms meanGap
#print axioms ceiling
#print axioms sextet
#print axioms countTag
#print axioms lengthCancel
#print axioms spectralGap
#print axioms factorBound
#print axioms positive
-- One chain, two tails, two pentagons of zero mean, one three-arm case.
theorem pentagons (r s : ℝ) (h : r ≤ 1) (k : s ≤ 1) :
    (1+2*r+s)/6 ≤ 2/3 := by linarith
theorem miss (r s : ℝ) (h : r ≤ 1) (k : s ≤ 1) :
    (1+2*r+s)/6 < (19/20)^3 := by
  linarith [pentagons r s h k]
#print axioms pentagons
#print axioms miss
end Gauge
