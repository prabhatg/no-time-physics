import Mathlib
namespace L426
open Set

-- Dual of a trace-preserving local operation on a commuting receiver effect.
theorem cut {R I : Type*} [Ring R] (s : Finset I) (l r : I → R) (b : R)
    (h : ∀ i ∈ s, b * r i = r i * b) (ht : (∑ i ∈ s, l i * r i) = 1) :
    (∑ i ∈ s, l i * (b * r i)) = b := by
  calc
    _ = ∑ i ∈ s, (l i * r i) * b := by
        apply Finset.sum_congr rfl
        intro i hi
        rw [h i hi, mul_assoc]
    _ = b := by rw [← Finset.sum_mul, ht, one_mul]

theorem chance (q : ℝ) : ((1-q)+q)/2=1/2 := by ring

-- f,g are position coordinates in a rotating frame, h is projected velocity.
theorem rotate (f g h w : ℝ) (hv : h^2+g^2+f^2 ≤ 1) :
    (h+w*g)^2 ≤ (1+w^2)*(1-f^2) := by
  have m := mul_le_mul_of_nonneg_left hv (show 0 ≤ 1+w^2 by positivity)
  nlinarith [sq_nonneg (w*h-g)]

theorem regularize (f v k r : ℝ) (hr : r^2 ≤ 1)
    (h : v^2 ≤ k^2*(1-f^2)) :
    (r*v)^2 ≤ k^2*(1-(r*f)^2) := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg r),
    mul_le_mul_of_nonneg_left hr (sq_nonneg k)]

theorem slopeBound (x v k : ℝ) (hx : x^2 < 1) (hk : 0 ≤ k)
    (h : v^2 ≤ k^2*(1-x^2)) :
    -(1 / Real.sqrt (1-x^2)) * v ≤ k := by
  have hp : 0 < 1-x^2 := by linarith
  have hd := Real.sqrt_pos.mpr hp
  have he : (k * Real.sqrt (1-x^2))^2 = k^2*(1-x^2) := by
    rw [mul_pow, Real.sq_sqrt hp.le]
  rw [neg_mul, div_mul_eq_mul_div, one_mul, ← neg_div]
  apply (div_le_iff₀ hd).mpr
  by_contra! hc
  nlinarith [mul_nonneg hk hd.le]

-- The mean-value step on any smooth interval after shrinking by r<1.
theorem angle (f v : ℝ → ℝ) (a b k : ℝ) (hab : a < b)
    (hc : ContinuousOn f (Icc a b)) (hk : 0 ≤ k)
    (hd : ∀ t ∈ Ioo a b, HasDerivAt f (v t) t)
    (hx : ∀ t ∈ Ioo a b, (f t)^2 < 1)
    (hs : ∀ t ∈ Ioo a b, (v t)^2 ≤ k^2*(1-(f t)^2)) :
    Real.arccos (f b) - Real.arccos (f a) ≤ k*(b-a) := by
  let d := fun t => -(1 / Real.sqrt (1-(f t)^2)) * v t
  have hder : ∀ t ∈ Ioo a b, HasDerivAt (fun z => Real.arccos (f z)) (d t) t := by
    intro t ht
    have h1 : f t ≠ -1 := by intro h; have h0 := hx t ht; rw [h] at h0; norm_num at h0
    have h2 : f t ≠ 1 := by intro h; have h0 := hx t ht; rw [h] at h0; norm_num at h0
    exact (Real.hasDerivAt_arccos h1 h2).comp t (hd t ht)
  obtain ⟨c,hm,he⟩ := exists_hasDerivAt_eq_slope _ d hab hc.arccos hder
  have hle : d c ≤ k := slopeBound _ _ _ (hx c hm) hk (hs c hm)
  rw [he] at hle
  exact (div_le_iff₀ (sub_pos.mpr hab)).mp hle

theorem blockThreshold (s p : ℝ) (h : (p/2)^2 ≤ s^2+(p/4)^2) :
    3*p^2 ≤ 16*s^2 := by nlinarith

theorem returnThreshold (s p a : ℝ) (h : p^2 ≤ s^2+(p-a)^2) :
    a*(2*p-a) ≤ s^2 := by nlinarith

theorem perfectReturn (s p : ℝ) (h : p^2 ≤ s^2+(p-p/4)^2) :
    7*p^2 ≤ 16*s^2 := by nlinarith

-- State coordinates (c,-w*q,q) in the co-rotating three-state frame.
theorem unit (q c w : ℝ) (h : c^2+(1+w^2)*q^2=1) :
    c^2+(-w*q)^2+q^2=1 := by nlinarith

theorem tangent (q c w : ℝ) :
    (-(1+w^2)*q-w*(-w*q), -w*c+w*c) = (-q,0) := by
  apply Prod.ext <;> simp <;> ring

theorem coherent (a b : ℝ) (h : a^2+b^2=1) :
    (a+b)^2/2 = (1+2*a*b)/2 := by nlinarith

theorem mixture (x : ℝ) (h : 0 < x) : x/x=1 := div_self h.ne'

#print axioms cut
#print axioms chance
#print axioms rotate
#print axioms regularize
#print axioms slopeBound
#print axioms angle
#print axioms blockThreshold
#print axioms returnThreshold
#print axioms perfectReturn
#print axioms unit
#print axioms tangent
#print axioms coherent
#print axioms mixture
end L426
