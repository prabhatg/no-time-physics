import Mathlib
namespace L514
open Finset

theorem conserved (a b : ℝ) (h : a^2+b^2=1) (n : ℝ) :
    n*a^2+(n+1)*b^2+a^2=n+1 := by
  linear_combination (n+1)*h

theorem passive (x y : ℝ) (h : x+y=1) (hy : 0 ≤ y) : x ≤ 1 := by linarith

theorem idler (g b : ℝ) (hc : g-b=1) : b=g-1 := by linarith

theorem step (x y : ℝ) : Real.exp (x+y)=Real.exp x*Real.exp y := Real.exp_add _ _

theorem pump (n e g : ℝ) (hg : g ≠ 0) : (n*g)*(e/g)=n*e := by field_simp <;> ring

theorem second (g : ℝ) : 2*g^2-g-g^2=g*(g-1) := by ring

theorem loss (g f : ℝ) : f^2*g*(g-1)+f*(1-f)*g=f*g*(1+f*(g-2)) := by ring

theorem branching (x p : ℝ) (hx : x > 0) (h : x*p=1) : p=1/x := by
  rw [eq_div_iff hx.ne']
  linarith

theorem reciprocal (x y : ℝ) (h : x*y=1) (a : 1 < x) (b : 0 < y) :
    y < 1 := by nlinarith

theorem ladder (g h a b : ℝ) (hg : g ≠ 0) (hh : h ≠ 0) :
    a/g*(g/h)*(h*b)=a*b := by field_simp <;> ring

theorem intercept (x y c : ℝ) : (x+c)-(y+c)=x-y := by ring

theorem transfer (s t v w : ℝ) (h1 : s ≤ v) (h2 : w ≤ t) :
    w-v ≤ t-s := by linarith

theorem shift (a b z : ℝ) (h : a ≠ 0) :
    a*(1+((b/a)*(1+z)-1))=b*(1+z) := by
  field_simp

theorem band (f : ℝ → ℝ) (w r x y : ℝ) :
    (f (w*(r*y))-f w)-(f (w*(r*x))-f w)
    = (f ((w*r)*y)-f (w*r))-(f ((w*r)*x)-f (w*r)) := by
  simp only [mul_assoc]
  ring

theorem nearFar (f : ℝ → ℝ) (hf : Monotone f) (l a b u : ℝ)
    (hl : l ≤ a) (hu : b ≤ u) : f b-f a ≤ f u-f l := by
  exact sub_le_sub (hf hu) (hf hl)

theorem cover (a b p q : ℝ) (ha : p ≤ a) (hb : p ≤ b)
    (hq : 0 ≤ q) (ht : q ≤ 1) : p ≤ q*a+(1-q)*b := by
  nlinarith only [mul_nonneg hq (sub_nonneg.mpr ha),
    mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hb)]

-- Each wavelength cell contributes nonnegative log gain d.
-- q is the fraction of its containing bin already traversed.
theorem envelope {n : ℕ} (a b p q d : Fin n → ℝ)
    (ha : ∀ i, p i ≤ a i) (hb : ∀ i, p i ≤ b i)
    (hq : ∀ i, 0 ≤ q i) (ht : ∀ i, q i ≤ 1) (hd : ∀ i, 0 ≤ d i) :
    ∑ i, p i*d i ≤ ∑ i, (q i*a i+(1-q i)*b i)*d i := by
  apply Finset.sum_le_sum
  intro i _
  exact mul_le_mul_of_nonneg_right (cover _ _ _ _ (ha i) (hb i) (hq i) (ht i)) (hd i)

theorem meanCancel {n : ℕ} (w y : Fin n → ℝ) (c : ℝ) (h : ∑ i, w i=0) :
    ∑ i, w i*(y i+c) = ∑ i, w i*y i := by
  simp_rw [mul_add]
  rw [Finset.sum_add_distrib, ← Finset.sum_mul, h, zero_mul, add_zero]

theorem profiled (a b c x : ℝ) (p : 0 < c) :
    a-b^2/c ≤ a-2*b*x+c*x^2 := by
  have ht : 0 ≤ (b-c*x)^2 / c := div_nonneg (sq_nonneg _) p.le
  have he : a-2*b*x+c*x^2-(a-b^2/c)=(b-c*x)^2/c := by
    field_simp
    <;> ring
  linarith

theorem logRatio (a b c : ℝ) : (a-(a-2*b+c))/2=b-c/2 := by ring

theorem evolution (m x b : ℝ) : m-x+(b+x)=m+b := by ring

theorem xiConcave (a r : ℝ) (ha : 1 ≤ a) :
    (a+(1-a)*r^2)-(a+(1-a)*r) ≤ (a+(1-a)*r)-1 := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr ha) (sq_nonneg (1-r))]

theorem xiConvex (g : ℝ) (h : 1 < g) : g-1 < g^2-g := by
  nlinarith only [sq_pos_of_pos (sub_pos.mpr h)]

theorem xiMismatch (a r g : ℝ) (ha : 1 ≤ a) (hg : 1 < g)
    (h : a+(1-a)*r=g) : a+(1-a)*r^2 ≠ g^2 := by
  intro e
  linarith only [xiConcave a r ha,xiConvex g hg,h,e]

theorem floorTest (s v x : ℝ) (h : s ≤ v) (p : 0 ≤ x) : s ≤ v+x := by linarith

theorem sameCone (x k c : ℝ) (h : x=k*c) : x^2=k^2*c^2 := by rw [h]; ring

theorem field (x y : ℝ) (a : x≠0) (b : y≠0) :
    x/y*(y/x)=1 := by field_simp

end L514
#print axioms L514.conserved
#print axioms L514.passive
#print axioms L514.idler
#print axioms L514.step
#print axioms L514.pump
#print axioms L514.second
#print axioms L514.loss
#print axioms L514.branching
#print axioms L514.reciprocal
#print axioms L514.ladder
#print axioms L514.intercept
#print axioms L514.transfer
#print axioms L514.shift
#print axioms L514.band
#print axioms L514.nearFar
#print axioms L514.cover
#print axioms L514.envelope
#print axioms L514.meanCancel
#print axioms L514.profiled
#print axioms L514.logRatio
#print axioms L514.evolution
#print axioms L514.xiConcave
#print axioms L514.xiConvex
#print axioms L514.xiMismatch
#print axioms L514.floorTest
#print axioms L514.sameCone
#print axioms L514.field
