import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Shape
variable (a b c d x y z t u v w r h p q k : ℝ)
-- Pair and triangle matrix traces for three rank-one subtractions.
noncomputable def loop (n x y z : ℝ) :=
  n-3*n+n^2*(x^2+y^2+z^2)-n^3*x*y*z
theorem equilateral : loop 4 (-(1/2)) (-(1/2)) (-(1/2))=12 := by
  unfold loop
  norm_num
theorem planar : loop 3 (-(1/2)) (-(1/2)) (-(1/2))=33/8 := by
  unfold loop
  norm_num
theorem gram (g : x^2+y^2+z^2=1+2*x*y*z) :
    loop 4 x y z=8-32*x*y*z := by
  unfold loop
  linear_combination 16*g
theorem one_space (g : x^2+y^2+z^2=1+2*x*y*z) :
    loop 2 x y z=0 := by
  unfold loop
  linear_combination 4*g
theorem odd_chiral (x₁ x₂ x₃ y₁ y₂ y₃ : ℝ)
    (mul : (ℝ × ℝ) → (ℝ × ℝ) → ℝ)
    (g : ∀ s t, mul s t = s.1*t.1+s.2*t.2) :
    mul (x₁*y₂*x₃,0) (0,y₁*x₂*y₃)=0 := by rw [g];simp
theorem iso (g : 0 < t) :
    1-4*(1/(1+t))* (2*(1/(1+t))-1)=(t^2+6*t-3)/(1+t)^2 := by
  have l : 0 < 1+t := by linarith
  field_simp
  ring
theorem unique (g : 0 ≤ x) (k : x<y) : x^2+6*x-3<y^2+6*y-3 := by nlinarith
theorem zero (g : r^2=3) : (2*r-3)^2+6*(2*r-3)-3=0 := by
  linear_combination 4*g
theorem bracket : (3/5:ℝ)^4+6*(3/5:ℝ)^2-3<0 ∧ 0<(4/5:ℝ)^4+6*(4/5:ℝ)^2-3 := by
  norm_num
theorem null_flip : (1-6*(1/3-x))= -(1-6*x) := by ring
theorem planar_flip : (1-8*(1/4-x))= -(1-8*x) := by ring

variable {ι : Type} (F : Finset ι)
theorem spin (X : ι → ℝ) (v : ι → ℝ)
    (traceless : ∑ i ∈ F, X i=0) (isotropic : ∀ i ∈ F, v i=a) :
    ∑ i ∈ F, X i*v i=0 := by
  calc
    _ = ∑ i ∈ F, X i*a := by
      apply Finset.sum_congr rfl
      intro i h
      rw [isotropic i h]
    _ = _ := by rw [← Finset.sum_mul,traceless,zero_mul]
theorem gaussian_split (L T : ι → ℝ) (weights : ι → ℝ)
    (orth : ∑ i ∈ F, weights i*(L i*T i)=0) :
    ∑ i ∈ F, weights i*(L i+x*T i)^2 =
      (∑ i ∈ F, weights i*L i^2)+x^2*(∑ i ∈ F, weights i*T i^2) := by
  calc
    _ = ∑ i ∈ F, (weights i*L i^2+2*x*(weights i*(L i*T i))+x^2*(weights i*T i^2)) := by
      apply Finset.sum_congr rfl
      intros
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.mul_sum,
          ← Finset.mul_sum,orth]
      ring
theorem monotone_size (hb : 0 < b) (hx : 0 < x) (h : x < y) :
    a-b/x < a-b/y := by
  have h' : 0 < y := by linarith
  have z : b/y < b/x := (div_lt_div_iff₀ h' hx).mpr (by nlinarith)
  linarith
theorem extrapolate (hx : x ≠ 0) : 2*(a-b/(2*x))-(a-b/x)=a := by
  field_simp
  ring
theorem amplitude_floor (hd : d ≥ 0) :
    d^3 ≤ (a^2+d)*(b^2+d)*(c^2+d) := by
  have e : d*d ≤ (a^2+d)*(b^2+d) :=
    mul_le_mul (by nlinarith) (by nlinarith) hd (by positivity)
  rw [show d^3=d*d*d by ring]
  exact mul_le_mul e (by nlinarith) hd (by positivity)
end Shape
#print axioms Shape.equilateral
#print axioms Shape.planar
#print axioms Shape.gram
#print axioms Shape.one_space
#print axioms Shape.odd_chiral
#print axioms Shape.iso
#print axioms Shape.unique
#print axioms Shape.zero
#print axioms Shape.bracket
#print axioms Shape.null_flip
#print axioms Shape.planar_flip
#print axioms Shape.spin
#print axioms Shape.gaussian_split
#print axioms Shape.monotone_size
#print axioms Shape.extrapolate
#print axioms Shape.amplitude_floor
