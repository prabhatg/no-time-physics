import Mathlib
open Finset
noncomputable section
namespace R359

-- Pump to light x, pump to mixed y, light to mixed z.
theorem recover (x y z : ℝ) :
    (x+y)+(y+z)-(x+z)=2*y := by ring

theorem fraction (x y z : ℝ) (h : x+y ≠ 0) :
    ((x+y)+(y+z)-(x+z))/(2*(x+y)) = y/(x+y) := by
  rw [recover]
  field_simp <;> ring

theorem commonGain (a b c g : ℝ) (hp : a ≠ 0) (hg : g ≠ 0) :
    (g*a+g*c-g*b)/(2*(g*a))=(a+c-b)/(2*a) := by
  field_simp <;> ring

theorem integrated {ι : Type} [Fintype ι] (x y z w : ι → ℝ) :
    (∑ i, w i * (x i+y i)) + (∑ i, w i * (y i+z i)) -
    (∑ i, w i * (x i+z i)) = 2 * ∑ i, w i * y i := by
  rw [← sum_add_distrib, ← sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem loss (x y z a b c : ℝ) :
    (x+y+a)+(y+z+c)-(x+z+b)-2*y = a+c-b := by ring

-- A unitary matrix has unit row sums of probabilities even without T.
theorem rowCap (p l m x y u v : ℝ)
    (hp : p=x+y) (hl : l=x+u) (hm : m=y+v)
    (hu : 0 ≤ u) (hv : 0 ≤ v) : p-l ≤ y ∧ y ≤ m := by
  constructor <;> linarith

theorem circulation (x y z t : ℝ) :
    (x-t)+(y+t)=x+y ∧ (x+t)+(z-t)=x+z ∧
    (y-t)+(z+t)=y+z := by
  constructor
  · ring
  constructor <;> ring

theorem swapMixture (x y z : ℝ) (hx : z ≤ x) (hy : z ≤ y)
    (hz : 0 ≤ z) (hp : x+y ≤ 1) :
    0 ≤ x-z ∧ 0 ≤ y-z ∧ 0 ≤ 2*z ∧ 0 ≤ 1-x-y ∧
    x-z+(y-z)+2*z+(1-x-y)=1 := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  ring

theorem fourthPort (x y z u v w t : ℝ) :
    (x+t)+(y-t)+u=x+y+u ∧ (x+t)+z+(v-t)=x+z+v ∧
    (y-t)+z+(w+t)=y+z+w ∧ u+(v-t)+(w+t)=u+v+w := by
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem rowRatio (p m y a : ℝ) (h : 0 < p-a) (hy : y ≤ m) :
    y/(p-a) ≤ m/(p-a) := by
  exact div_le_div_of_nonneg_right hy h.le

theorem robustCap (p m y a g P M e r : ℝ)
    (hg : 0 < g) (hp : P-e ≤ g*p) (hm : g*m ≤ M+e)
    (ha : g*a ≤ r) (hy : y ≤ m) (hn : 0 ≤ y)
    (hd : 0 < P-e-r) : y/(p-a) ≤ (M+e)/(P-e-r) := by
  have h1 : P-e-r ≤ g*(p-a) := by linarith
  have h2 : 0 < p-a := by
    by_contra! he
    have h3 := mul_nonpos_of_nonneg_of_nonpos hg.le he
    linarith
  rw [div_le_div_iff₀ h2 hd]
  calc
    _ ≤ y * (g*(p-a)) := mul_le_mul_of_nonneg_left h1 hn
    _ = (g*y)*(p-a) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right
      (le_trans (mul_le_mul_of_nonneg_left hy hg.le) hm) h2.le

theorem contrast (q r : ℝ) :
    (1-q)+q*r = 1-q*(1-r) := by ring

theorem phaseDeficit (re im : ℝ) :
    1-(re^2+im^2) = 2*(1-re)-((1-re)^2+im^2) := by ring

theorem returnVariance (a b t : ℝ) :
    t*a^2 + (1-t)*b^2 - (t*a+(1-t)*b)^2 =
      t*(1-t)*(a-b)^2 := by ring

-- Square of the resonant return amplitude plus all conversions.
theorem optical (p l m d : ℝ) :
    d^2 + (l+m-p)^2 + 4*p*l + 4*p*m = d^2 + (p+l+m)^2 := by ring

theorem absorptive (p l m : ℝ) (h : p ≠ 0) (k : l+m ≠ 0) :
    (4*p*m)/(4*p*l+4*p*m) = m/(l+m) := by
  rw [← mul_add]
  field_simp <;> ring

theorem inverse (a b c : ℝ) :
    (a-(a+b+c)/2)^2+a*b+a*c=((a+b+c)/2)^2 := by ring

theorem orthogonal (a b c : ℝ) :
    (a-(a+b+c)/2)+(b-(a+b+c)/2)+c=0 := by ring

theorem resonantConstraint (p l m d : ℝ) :
    (2*p+2*l+2*m)^2 ≤ 4*(d^2+(p+l+m)^2) := by
  nlinarith [sq_nonneg d]

theorem staticEscape (s : ℝ) (h : s = 0 ∨ s = -2 ∨ s = -4) :
    s*(s+2)*(s+4)=0 := by
  rcases h with h|h|h <;> rw [h] <;> norm_num

theorem efficiency (x y a b : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hp : 0 < x+y) :
    0 < a*x + b*y := by
  rcases lt_or_eq_of_le hx with h|h
  · exact add_pos_of_pos_of_nonneg (mul_pos ha h) (mul_nonneg hb.le hy)
  · have k : 0 < y := by linarith
    exact add_pos_of_nonneg_of_pos (mul_nonneg ha.le hx) (mul_pos hb k)

theorem strain (p l m dp dl dm : ℝ) :
    ((dp+dm-dl)*p-(p+m-l)*dp)/(2*p^2) =
    ((dm-dl)*p-(m-l)*dp)/(2*p^2) := by ring

theorem scaleInvariant (n t k : ℝ) (hk : k ≠ 0) :
    (n/k^4)*(k*t)^4=n*t^4 := by field_simp <;> ring


-- The combined test index may include a momentum and a source label.
theorem pickGram {ι κ : Type} [Fintype ι] [Fintype κ]
    (v : ι → κ → ℝ) (u : ι → ℝ) (c : κ → ℝ) (hc : ∀ j, 0 ≤ c j) :
    0 ≤ ∑ i, ∑ k, ∑ j, c j * (u i * v i j) * (u k * v k j) := by
  calc
    _ = ∑ j, ∑ i, ∑ k, c j * (u i * v i j) * (u k * v k j) := by
      conv_lhs =>
        enter [2, i]
        rw [Finset.sum_comm]
      rw [Finset.sum_comm]
    _ = ∑ j, c j * (∑ i, u i * v i j)^2 := by
      apply Finset.sum_congr rfl
      intro j _
      rw [sq, ← mul_assoc, Finset.mul_sum, Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro i _
      rw [Finset.mul_sum]
    _ ≥ 0 := by
      apply Finset.sum_nonneg
      intro j _
      exact mul_nonneg (hc j) (sq_nonneg _)

theorem pickDivided (t s z : ℝ) (a : t ≠ s) (b : t ≠ z) (c : s ≠ z) :
    (t/(t-s)-t/(t-z))/(s-z) = t/((t-s)*(t-z)) := by
  have h1 := sub_ne_zero.mpr a
  have h2 := sub_ne_zero.mpr b
  have h3 := sub_ne_zero.mpr c
  field_simp <;> ring

theorem cutSum (p l m g : ℝ) :
    g*(p+l+m)=g*p+g*l+g*m := by ring

theorem clockBudget (rho T gamma : ℝ) (hg : gamma ≠ 0) :
    (rho*gamma^4)*(T/gamma)^4=rho*T^4 := by field_simp <;> ring

theorem clockWindow (n mu e : ℝ) (h : 0 < mu) :
    ((1-e)^4 ≤ n/mu ∧ n/mu ≤ (1+e)^4) ↔
    ((1-e)^4*mu ≤ n ∧ n ≤ (1+e)^4*mu) := by
  rw [le_div_iff₀ h, div_le_iff₀ h]

end R359
#print axioms R359.recover
#print axioms R359.fraction
#print axioms R359.commonGain
#print axioms R359.integrated
#print axioms R359.loss
#print axioms R359.rowCap
#print axioms R359.circulation
#print axioms R359.swapMixture
#print axioms R359.fourthPort
#print axioms R359.rowRatio
#print axioms R359.robustCap
#print axioms R359.contrast
#print axioms R359.phaseDeficit
#print axioms R359.returnVariance
#print axioms R359.optical
#print axioms R359.absorptive
#print axioms R359.inverse
#print axioms R359.orthogonal
#print axioms R359.resonantConstraint
#print axioms R359.staticEscape
#print axioms R359.efficiency
#print axioms R359.strain
#print axioms R359.scaleInvariant
#print axioms R359.pickGram
#print axioms R359.pickDivided
#print axioms R359.cutSum
#print axioms R359.clockBudget
#print axioms R359.clockWindow
