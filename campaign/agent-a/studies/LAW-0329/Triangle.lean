import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Triangle
variable (a b c d e f g h m s t x y z : ℝ)
theorem wick_centered (gauss : h=a*b+c*c+c*c) :
    h-a*b=2*c^2 := by rw [gauss];ring
theorem wick_nonneg (gauss : h=a*b+c*c+c*c) :
    0 ≤ h-a*b := by rw [wick_centered a b c h gauss];positivity
theorem wick_three (pair : f=a*b+2*x^2) (other : g=b*c+2*y^2)
    (last : h=a*c+2*z^2)
    (wick : d=a*b*c+2*(x*x*c+y*y*a+z*z*b)+8*x*y*z) :
    d-a*g-b*h-c*f+2*a*b*c=8*x*y*z := by rw [pair,other,last,wick];ring
theorem invariant_pair : 8*(4-8+16)*4*a^2=384*a^2 := by ring
theorem invariant_three : 64*8*(-8+16*(3/4)+64/8)*a^3=6144*a^3 := by ring
theorem normalized : 3*(6144*a^3)^2=2*(384*a^2)^3 := by ring
theorem mirror_pair : (3*(1/3-x)-1/2)^2=(3*x-1/2)^2 := by ring
theorem mirror_triangle : (3*(1/3-x)-1/2)^3= -(3*x-1/2)^3 := by ring
theorem geometry_sign (ha : 4/11 ≤ a) (hb : 4/11 ≤ b) (hc : 4/11 ≤ c) :
    0 < -8+16*(a^2+b^2+c^2)+64*a*b*c := by
  have h : (4/11:ℝ)*(4/11)*(4/11) ≤ a*b*c := by
    have pa : 0 ≤ a := by linarith
    have pb : 0 ≤ b := by linarith
    exact mul_le_mul (mul_le_mul ha hb (by norm_num) pa) hc (by norm_num) (by positivity)
  nlinarith [sq_nonneg (a-4/11),sq_nonneg (b-4/11),sq_nonneg (c-4/11)]
theorem overlap_sign (hs : 0 < s) (hb : s ≤ 11/10) (ha : 2/5 ≤ a) :
    4/11 ≤ a/s := by rw [le_div_iff₀ hs];linarith
theorem centered_spin (p : ℝ) :
    p*(x+z)^2+(1-p)*(y+z)^2 =
    p*x^2+(1-p)*y^2+z^2+2*z*(p*x+(1-p)*y) := by ring
theorem cut (hs : s ≠ 0) :
    s*(x-1/4)+(s/4-m^2)/3 = s*(x-(1/6+m^2/(3*s))) := by
  field_simp
  ring
theorem split (h : (x-a)^2=(y-a)^2) : x=y ∨ x+y=2*a := by
  have p : (x-y)*(x+y-2*a)=0 := by linarith
  rcases mul_eq_zero.mp p with g|g
  · left;linarith
  · right;linarith
theorem two_bands (ha : (x-a)^2=(y-a)^2) (hb : (x-b)^2=(y-b)^2) (g : a ≠ b) :
    x=y := by
  rcases split a x y ha with h|h
  · exact h
  rcases split b x y hb with t|t
  · exact t
  exact (g (by linarith)).elim
theorem band_shift (hm : 0 < m) (hs : 0 < s) (h : s<t) :
    1/6+m^2/(3*t)<1/6+m^2/(3*s) := by
  have ht : 0 < t := by linarith
  apply add_lt_add_left
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  exact mul_lt_mul_of_pos_left (by linarith) (by positivity)

variable {ι : Type} (F : Finset ι)
theorem spin_projection (p A : ι → ℝ) (norm : ∑ i ∈ F, p i=1)
    (center : ∑ i ∈ F, p i*A i=0) :
    (∑ i ∈ F, p i*(A i+x)^2) = (∑ i ∈ F, p i*(A i)^2)+x^2 := by
  calc
    _ = ∑ i ∈ F, (p i*A i^2+2*x*(p i*A i)+x^2*p i) := by
      apply Finset.sum_congr rfl
      intros
      ring
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum,center,norm]
      ring
theorem psd (p A : ι → ℝ) (norm : ∑ i ∈ F, p i=1)
    (center : ∑ i ∈ F, p i*A i=0) :
    (∑ i ∈ F, p i*(A i)^2) ≤ ∑ i ∈ F, p i*(A i+x)^2 := by
  rw [spin_projection x F p A norm center]
  exact le_add_of_nonneg_right (sq_nonneg _)

-- Three absolute-distance readings with a common but unknown gain.
theorem three_gain (ha : g*(x-a)^2=h*(y-a)^2)
    (hb : g*(x-b)^2=h*(y-b)^2) (hc : g*(x-c)^2=h*(y-c)^2)
    (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c) (hg : 0 < g) : g=h ∧ x=y := by
  have k : (a-b)*((g-h)*(a+b)-2*(g*x-h*y))=0 := by
    linear_combination ha-hb
  have l : (a-c)*((g-h)*(a+c)-2*(g*x-h*y))=0 := by
    linear_combination ha-hc
  have v := (mul_eq_zero.mp k).resolve_left (sub_ne_zero.mpr ab)
  have w := (mul_eq_zero.mp l).resolve_left (sub_ne_zero.mpr ac)
  have z : (g-h)*(b-c)=0 := by linear_combination v-w
  have p := sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (sub_ne_zero.mpr bc))
  refine ⟨p, ?_⟩
  rw [← p] at v
  have u : g*(x-y)=0 := by linear_combination -v/2
  exact sub_eq_zero.mp ((mul_eq_zero.mp u).resolve_left (ne_of_gt hg))

theorem gram_wick (X Y : ι → ℝ) :
    (∑ i ∈ F, ∑ j ∈ F, (X i * X j)*(Y i*Y j)) =
    (∑ i ∈ F, X i*Y i)^2 := by
  rw [pow_two,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro i _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intros
  ring

-- Direct second-chaos contraction in a finite Gaussian family.
theorem finite_wick (X Y : ι → ℝ) (E : ℝ)
    (four : E=∑ i ∈ F, ∑ j ∈ F,
      (X i^2 * Y j^2 + 2*((X i*X j)*(Y i*Y j)))) :
    E - (∑ i ∈ F, X i^2)*(∑ j ∈ F, Y j^2) = 2*(∑ i ∈ F, X i*Y i)^2 := by
  rw [four, ← gram_wick F X Y]
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
  ring

end Triangle
#print axioms Triangle.wick_centered
#print axioms Triangle.wick_nonneg
#print axioms Triangle.wick_three
#print axioms Triangle.invariant_pair
#print axioms Triangle.invariant_three
#print axioms Triangle.normalized
#print axioms Triangle.mirror_pair
#print axioms Triangle.mirror_triangle
#print axioms Triangle.geometry_sign
#print axioms Triangle.overlap_sign
#print axioms Triangle.centered_spin
#print axioms Triangle.cut
#print axioms Triangle.split
#print axioms Triangle.two_bands
#print axioms Triangle.band_shift
#print axioms Triangle.spin_projection
#print axioms Triangle.psd
#print axioms Triangle.three_gain
#print axioms Triangle.gram_wick
#print axioms Triangle.finite_wick
