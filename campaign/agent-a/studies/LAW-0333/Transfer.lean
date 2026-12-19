import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace Transfer
variable (k z l r a b c d μ : ℝ)
def om (k t : ℝ) := 1+k*t^2

theorem cross :
    om k z * om k (z+l+r) - om k (z+l) * om k (z+r) =
    k*l*r*(2-k*(z*(z+l+r)+(z+l)*(z+r))) := by
  unfold om
  ring

theorem product_max (ha : a^2≤1) (hb : b^2≤1) : a*b≤1 := by
  nlinarith [sq_nonneg (a-b)]

theorem positive_minor (hk : 0<k) (hu : k<1) (hl : 0<l) (hr : 0<r)
    (h1 : z^2≤1) (h2 : (z+l)^2≤1) (h3 : (z+r)^2≤1) (h4 : (z+l+r)^2≤1) :
    (om k (z+l))^2 * (om k (z+r))^2 < (om k z)^2 * (om k (z+l+r))^2 := by
  have H := add_le_add (product_max _ _ h1 h4) (product_max _ _ h2 h3)
  have R : 0 < 2-k*(z*(z+l+r)+(z+l)*(z+r)) := by
    linarith [mul_le_mul_of_nonneg_left H hk.le]
  have P : om k (z+l) * om k (z+r) < om k z * om k (z+l+r) := by
    apply sub_pos.mp
    rw [cross]
    positivity
  rw [← mul_pow,← mul_pow]
  have A : 0<om k (z+l)*om k (z+r) := by unfold om; positivity
  nlinarith

theorem complementary (h1 : a+b=1/2) (h2 : b<a) : b<1/4 ∧ 1/4<a := by
  constructor <;> linarith

theorem term_drop (n : ℕ) (hn : 2≤(n:ℝ)+1) (hμ : 0≤μ) (hm : μ≤2)
    (h : ((n:ℝ)+1)*b≤a) (hb : 0≤b) :
    μ^(n+1)*b ≤ μ^n*a := by
  rw [pow_succ,mul_assoc]
  exact mul_le_mul_of_nonneg_left ((mul_le_mul_of_nonneg_right (le_trans hm hn) hb).trans h) (pow_nonneg hμ n)

theorem bracket (A B : ℝ) (ha : a ≤ A) (hb : A ≤ b)
    (hc : c ≤ B) (hd : B ≤ d) : a-d ≤ A-B ∧ A-B ≤ b-c := by
  constructor <;> linarith

theorem small_signal (gap u v : ℝ) (hp : 0 < μ)
    (ht : 1-μ+μ^2*a-μ^3*c ≤ u)
    (hx : v ≤ 1-μ+μ^2*b)
    (hd : gap=a-b) (hc : μ*c<gap) : v<u := by
  have H : 0<μ^2*(gap-μ*c) := by have := sub_pos.mpr hc; positivity
  rw [hd] at H
  linarith

theorem mass_blind (h : 0<k) (hz : 0<z) :
    (a/k^2) / (z/k^2) = a/z := by field_simp
theorem area_blind (h : 0<k) : (a/k^2)*(k^2*z) = a*z := by field_simp; ring
theorem fixed_mass (h : 0<k) (hz : 0<z) (ha : 0<a)
    (he : a/(z/k^2)=a/z) : k=1 := by
  field_simp at he
  exact he.resolve_right (by linarith)
theorem visible (h : 0<k) (h1 : 0<a) (h2 : a<b) :
    a/(b:ℝ)<(a+k)/(b+k) := by
  have hb := lt_trans h1 h2
  apply (div_lt_div_iff₀ hb (by positivity : 0<b+k)).mpr
  nlinarith
theorem response (h : 0<k) (h1 : 0<a) (h2 : a<b) :
    (a+k)/(b+k)-a/b = k*(b-a)/(b*(b+k)) := by
  have hb := lt_trans h1 h2
  field_simp
  ring
theorem second_difference : (0:ℝ)^2-2*1^2+2^2=2 := by norm_num

theorem unchanged (u v : ℝ) (hu : a*b=c*d) : (u+a*b*v) = u+c*d*v := by rw [hu]
noncomputable def gap2 : ℝ := 116801/1966356
noncomputable def gap3 : ℝ := 86037099923/2409226563744-4187165845/200768880312
noncomputable def x4 : ℝ := 8449345593795985/7720202696111313408

theorem window (hm : 0<μ) (hu : μ≤2)
    (hn : μ^2*(gap2-μ*gap3-μ^2*x4) ≤ a-b) : μ^2/40 < a-b := by
  have g3 : 0 ≤ gap3 := by unfold gap3; norm_num
  have g4 : 0 ≤ x4 := by unfold x4; norm_num
  have h : 1/40 < gap2-2*gap3-4*x4 := by unfold gap2 gap3 x4; norm_num
  have sq : μ^2 ≤ 4 := by nlinarith
  have lower : 1/40 < gap2-μ*gap3-μ^2*x4 := by
    linarith [mul_le_mul_of_nonneg_right hu g3,mul_le_mul_of_nonneg_right sq g4]
  linarith [mul_lt_mul_of_pos_left lower (sq_pos_of_pos hm)]
end Transfer
#print axioms Transfer.cross
#print axioms Transfer.product_max
#print axioms Transfer.positive_minor
#print axioms Transfer.complementary
#print axioms Transfer.term_drop
#print axioms Transfer.bracket
#print axioms Transfer.small_signal
#print axioms Transfer.mass_blind
#print axioms Transfer.area_blind
#print axioms Transfer.fixed_mass
#print axioms Transfer.visible
#print axioms Transfer.response
#print axioms Transfer.second_difference
#print axioms Transfer.unchanged
#print axioms Transfer.window
