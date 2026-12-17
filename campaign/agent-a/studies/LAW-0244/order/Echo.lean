import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Echo
variable {ι : Type}

theorem counted (x y u v : ℝ)
    (h : x-1 ≤ u ∧ u ≤ x+1) (k : y-1 ≤ v ∧ v ≤ y+1) :
    x-y-2 ≤ u-v ∧ u-v ≤ x-y+2 := by constructor <;> linarith

theorem resolve (x y u : ℝ) (h : x+4 < y) (a : u ≤ x+2) (b : y-2 ≤ u) :
    False := by linarith

theorem delay (L c d p : ℝ) :
    2*(L+p)+c*d = 2*L+(c*d+2*p) := by ring

theorem cancel (x j a t f : ℝ) :
    (a*x^2+t+(j+2)*f) - 2*(a*x+t+(j+1)*f) + (a+t+j*f) =
      a*(1-x)^2 := by ring

theorem nulltest (a x z : ℝ) :
    a*x^4 - (2+2*z)*a*x^3 + (1+4*z+z^2)*a*x^2 -
      (2*z+2*z^2)*a*x + z^2*a = a*(1-x)^2*(x-z)^2 := by ring

theorem noSpread (s : Finset ι) (w x : ι → ℝ) (z : ℝ)
    (hw : ∀ i ∈ s, 0 < w i)
    (h : ∑ i ∈ s, w i * (x i-z)^2 = 0) :
    ∀ i ∈ s, x i = z := by
  have hn : ∀ i ∈ s, 0 ≤ w i * (x i-z)^2 :=
    fun i hi => mul_nonneg (hw i hi).le (sq_nonneg _)
  intro i hi
  have he := (Finset.sum_eq_zero_iff_of_nonneg hn).mp h i hi
  have h0 := (mul_eq_zero.mp he).resolve_left (hw i hi).ne'
  nlinarith

theorem outside (s : Finset ι) (w x : ι → ℝ) (z d : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hd : ∀ i ∈ s, d^2 ≤ (x i-z)^2) :
    d^2 * (∑ i ∈ s, w i) ≤ ∑ i ∈ s, w i * (x i-z)^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_left (hd i hi) (hw i hi)

-- When the reciprocal detector response has a strict supporting line.
theorem normBound (s : Finset ι) (w x g : ι → ℝ) (z b k : ℝ)
    (hw : ∀ i ∈ s, 0 < w i)
    (ht : ∀ i ∈ s, b + k*(x i-z) ≤ g i)
    (he : ∀ i ∈ s, g i = b + k*(x i-z) → x i = z)
    (hm : ∑ i ∈ s, w i*(x i-z) = 0)
    (hs : ∑ i ∈ s, w i*g i = b*(∑ i ∈ s, w i)) :
    ∀ i ∈ s, x i = z := by
  have hn : ∀ i ∈ s, 0 ≤ w i * (g i - (b+k*(x i-z))) :=
    fun i hi => mul_nonneg (hw i hi).le (sub_nonneg.mpr (ht i hi))
  have h0 : ∑ i ∈ s, w i * (g i - (b+k*(x i-z))) = 0 := by
    calc
      _ = ∑ i ∈ s, (w i*g i - b*w i - k*(w i*(x i-z))) :=
        Finset.sum_congr rfl (by intros; ring)
      _ = 0 := by rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
                      ← Finset.mul_sum, hm, hs]; ring
  intro i hi
  exact he i hi (sub_eq_zero.mp ((mul_eq_zero.mp
    ((Finset.sum_eq_zero_iff_of_nonneg hn).mp h0 i hi)).resolve_left (hw i hi).ne'))

theorem noise (a b c d e h : ℝ)
    (ha : -h ≤ a ∧ a ≤ h) (hb : -h ≤ b ∧ b ≤ h) (hc : -h ≤ c ∧ c ≤ h)
    (hd : -h ≤ d ∧ d ≤ h) (he : -h ≤ e ∧ e ≤ h) :
    -9*h ≤ a/4-3*b/2+13*c/4-3*d+e ∧
    a/4-3*b/2+13*c/4-3*d+e ≤ 9*h := by constructor <;> linarith

#print axioms counted
#print axioms resolve
#print axioms delay
#print axioms cancel
#print axioms nulltest
#print axioms noSpread
#print axioms outside
#print axioms normBound
#print axioms noise
end Echo

namespace Ratios
variable {ι : Type}
theorem step (x y z a b c : ℝ) (hy : 0 < y)
    (h : a*y = b*x) (k : b*z = c*y) : a*z = c*x := by
  apply mul_right_cancel₀ hy.ne'
  calc
    _ = a*y*z := by ring
    _ = b*z*x := by rw [h]; ring
    _ = _ := by rw [k]; ring

theorem pathUnique (E : ι → ι → Prop) (x y : ι → ℝ)
    (hx : ∀ i, 0 < x i) (h : ∀ i j, E i j → y i*x j = y j*x i)
    (i j : ι) (p : Relation.ReflTransGen E i j) : y i*x j = y j*x i := by
  induction p with
  | refl => rfl
  | tail _ e ih => exact step _ _ _ _ _ _ (hx _) ih (h _ _ e)

theorem rescale (x y a b : ℝ) (h : a=b) :
    (a*x)*y=(b*y)*x := by rw [h]; ring

#print axioms step
#print axioms pathUnique
#print axioms rescale
end Ratios
