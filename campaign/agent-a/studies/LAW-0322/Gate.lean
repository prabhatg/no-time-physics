import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
open Finset
namespace Pulse
variable {ι : Type} [Fintype ι]
-- Normalized conditional Gibbs null, allowing a common multiplicative factor.
theorem nullGate (p r : ι → ℝ) (k : ℝ) (hk : k ≠ 0) (i : ι) :
    p i*(k*r i)/(∑ j,p j*(k*r j))=p i*r i/(∑ j,p j*r j) := by
  have h (j : ι) : p j*(k*r j)=k*(p j*r j) := by ring
  simp_rw [h,← mul_sum]
  exact mul_div_mul_left _ _ hk

theorem product (p a b : ι → ℝ) :
    ∑ i,∑ j,p i*p j*(a i*b j)=(∑ i,p i*a i)*(∑ j,p j*b j) := by
  rw [sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  ring
theorem bias (p c s : ι → ℝ) :
    (∑ i,∑ j,p i*p j*(c i*c j+s i*s j))=
    (∑ i,p i*c i)^2+(∑ i,p i*s i)^2 := by
  simp_rw [mul_add,sum_add_distrib]
  rw [product,product];ring
theorem total (p c s : ι → ℝ) :
    (∑ i,∑ j,p i*p j*(c i*c j-s i*s j))^2+
    (∑ i,∑ j,p i*p j*(c i*s j+s i*c j))^2=
    ((∑ i,p i*c i)^2+(∑ i,p i*s i)^2)^2 := by
  simp_rw [mul_sub,mul_add,sum_add_distrib,sum_sub_distrib]
  rw [product,product,product,product];ring
theorem variance (p a : ι → ℝ) (h : ∑ i,p i=1) :
    (∑ i,∑ j,p i*p j*(a i-a j)^2) =
    2*((∑ i,p i*(a i)^2)-(∑ i,p i*a i)^2) := by
  have f (i j : ι) : p i*p j*(a i-a j)^2 =
      p i*(a i)^2*p j + p i*(p j*a j^2)-2*(p i*p j*(a i*a j)) := by ring
  simp_rw [f,sum_sub_distrib,sum_add_distrib,← mul_sum,h,mul_one]
  rw [← sum_mul, h, one_mul,product]; ring
theorem switch (b k : ℝ) :
    (1+b)/2*((1-k)/2)+(1-b)/2*((1+k)/2)=(1-b*k)/2 := by ring
theorem unital (k : ℝ) : (1-0*k)/2=(1:ℝ)/2 := by ring
theorem twoPass (c s : ℝ) (unit : c^2+s^2=1) :
    c^2-s^2=2*c^2-1 ∧ c^2+s^2=1 := by constructor <;> linarith
theorem record (c : ℝ) : c^2=(1+(2*c^2-1))/2 := by ring
theorem passive (x y : ℝ) (a : x≤1) (b : y≤1) : x+y-x*y≤1 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]
theorem curvature (a b v : ℝ) (variance : b-a^2=v) (h : 0≤v) :
    a^2≤b := by linarith
theorem doubleBound (p x : ι → ℝ) (hp : ∀ i,0≤p i) (hs : ∑ i,p i=1) :
    2*(∑ i,p i*x i)^2-1 ≤ ∑ i,p i*(2*(x i)^2-1) := by
  let y := ∑ i,p i*x i
  have h : 0 ≤ ∑ i,p i*(x i-y)^2 := sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  have f (i : ι) : p i*(x i-y)^2=p i*x i^2-2*y*(p i*x i)+y^2*p i := by ring
  have g (i : ι) : p i*(2*(x i)^2-1)=2*(p i*x i^2)-p i := by ring
  simp_rw [f,sum_add_distrib,sum_sub_distrib,← mul_sum,hs] at h
  simp_rw [g,sum_sub_distrib,← mul_sum,hs]
  unfold y at h
  nlinarith only [h]
theorem energy (a b c : ℝ) : (a+c)-(b+c)=a-b := by ring
theorem halfAlias (p c : ℝ) : p*(1-c)/2+p*(1+c)/2=p := by ring
theorem scale (e t b l : ℝ) (h : l ≠ 0) :
    e*l*(t/l)=e*t ∧ e*l*(b/l)=e*b := by constructor <;> field_simp <;> ring
end Pulse
#print axioms Pulse.nullGate
#print axioms Pulse.product
#print axioms Pulse.bias
#print axioms Pulse.total
#print axioms Pulse.variance
#print axioms Pulse.switch
#print axioms Pulse.unital
#print axioms Pulse.twoPass
#print axioms Pulse.record
#print axioms Pulse.passive
#print axioms Pulse.curvature
#print axioms Pulse.doubleBound
#print axioms Pulse.energy
#print axioms Pulse.halfAlias
#print axioms Pulse.scale
