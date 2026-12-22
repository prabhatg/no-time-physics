import Mathlib
namespace L418

-- Closure kills arbitrary additive path terms, offsets and shared LO phases.
theorem splitCancel (a b x y z : ℝ) :
    (a+b+z-x) - (a+y-x) - (b+z-y) = 0 := by ring

theorem beat (a b l s h : ℝ) :
    ((a+l+h)-(b+s+h))-(a-b)=l-s := by ring

theorem traceMark (x y z sign : ℝ) (h : x^2+y^2+z^2=1) :
    sign*x^2+sign*y^2+sign*z^2=3*(sign/3) := by
  linear_combination sign*h

theorem weightedTrace {n : Type} [Fintype n] (x y z c w : n → ℝ)
    (h : ∀ i, x i + y i + z i = 3*c i) :
    (∑ i, w i*x i) + (∑ i, w i*y i) + (∑ i, w i*z i) =
      3*(∑ i, w i*c i) := by
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  linear_combination w i * h i

-- Centered, real components of a Fourier bin, covariance is their dot product.
theorem crossSpectrum {n : Type} [Fintype n] [DecidableEq n] (w : n → ℝ) (K : n → n → ℝ)
    (h : ∀ i j, K i j = if i = j then (1:ℝ)/9 else 0) :
    (∑ i, ∑ j, w i * w j * K i j) = (∑ i, (w i)^2)/9 := by
  simp only [h, mul_ite, mul_zero, Finset.sum_ite_eq, Finset.mem_univ, if_true]
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem independentNoCopy (g v a b noise : ℝ)
    (hg : 0 < g) (hv : 0 < v) (hi : noise=0) :
    a*b*noise ≠ g^2*v/9 := by
  rw [hi,mul_zero]
  exact ne_of_lt (by positivity)

theorem orthogonalDark (k : ℝ) : k/9-k/9=0 := by ring

theorem triangular (s r p q : ℝ) (h : s=r+p) :
    s-q-(p-q)=r := by linarith

theorem randomFloor (m x y k : ℝ) (h : m ≤ k) :
    m*(x-y)^2 ≤ k*(x-y)^2 := mul_le_mul_of_nonneg_right h (sq_nonneg _)

theorem commonRival (g v : ℝ) :
    g^2*v/9+ (4*g^2*v/45) = g^2*v/5 := by ring

theorem projected (a b x y : ℝ) (h : a-b=x-y) :
    (a-b)^2=(x-y)^2 := by rw [h]

theorem secondMomentStep (n s h : ℝ) (hn : n ≠ 0) (hs : s=n-1) :
    (2*(n-1)-h)+2*s/n+n*(1/n)^2=2*n-(h+1/n) := by
  rw [hs]; field_simp; ring
end L418
#print axioms L418.splitCancel
#print axioms L418.beat
#print axioms L418.traceMark
#print axioms L418.weightedTrace
#print axioms L418.crossSpectrum
#print axioms L418.independentNoCopy
#print axioms L418.orthogonalDark
#print axioms L418.triangular
#print axioms L418.randomFloor
#print axioms L418.commonRival
#print axioms L418.projected
#print axioms L418.secondMomentStep
