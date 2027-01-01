import Mathlib
namespace L509

theorem tangent (x : ℝ) (hx : 0 ≤ x) :
    0 ≤ 2-3*x+x^3 := by
  have a : 0 ≤ (x-1)^2*(x+2) := mul_nonneg (sq_nonneg _) (by linarith)
  linarith

theorem chargeBound (M f r : ℝ) (hf : 0 < f)
    (dual : ∀ b : ℝ, 0 ≤ b → (9/5)*f^2*b^2*r-2*b^3 ≤ f*M*r)
    (hr : 0 < r) : (27/125)*f^5*r^2 ≤ M := by
  have H := dual (3*f^2*r/5) (by positivity)
  apply le_of_mul_le_mul_left _ (show 0 < f*r by positivity)
  linarith

theorem optimalTrial (b q : ℝ) (hb : 0 ≤ b) (hq : 0 ≤ q) :
    9/5*q*b^2-2*b^3 ≤ 27/125*q^3 := by
  have z : 0 ≤ (b-3*q/5)^2*(2*b+3*q/5) :=
    mul_nonneg (sq_nonneg _) (by linarith)
  linarith

theorem coreSignal (M f r L : ℝ) (hf : 98/100 ≤ f)
    (hr : 281/100 ≤ r) (h : (27/125)*f^5*r^2 ≤ M)
    (hl : 67/100*M ≤ L) : 1 < L := by
  have z : (27/125 : ℝ)*(98/100)^5*(281/100)^2 ≤ 27/125*f^5*r^2 := by gcongr
  linarith

theorem templeMargin (a v g t : ℝ) (ha : 72/1000 ≤ a)
    (hv : v ≤ (1/50)^2 * (4*2/5/3)) (hg : 37/100 ≤ g)
    (ht : a/50-v/g ≤ t) : 1/2000 < t := by
  have gp : 0 < g := by linarith
  have r : v/g ≤ 6/10000 := (div_le_iff₀ gp).mpr (by linarith)
  linarith

theorem boundVsLamb (x : ℝ) (hx : x ≤ 865/1000) (h : 0 ≤ x) : x^2 < 3/4 := by
  have b : x^2 ≤ (865/1000 : ℝ)^2 := by gcongr
  linarith

theorem fieldFluctuation (x u : ℝ) : x^2 ≥ 2*x*u-u^2 := by
  nlinarith [sq_nonneg (x-u)]

theorem fluxConvolution (a b c d : ℝ) (h : c^2+d^2 ≤ 1) :
    (a*c-b*d)^2+(a*d+b*c)^2 ≤ a^2+b^2 := by
  nlinarith [mul_le_mul_of_nonneg_left h (add_nonneg (sq_nonneg a) (sq_nonneg b))]

theorem supportCost (e p m : ℝ) (h : e ≤ 3*p) (hm : e+p ≤ m) :
    4*e ≤ 3*m := by linarith

theorem surfaceMinimum (r s : ℝ) (hr : 0 < r) (hs : 0 < s) :
    3*s^2 ≤ 2*s^3/r+r^2 := by
  rw [← sub_le_iff_le_add, le_div_iff₀ hr]
  have z : 0 ≤ (r-s)^2*(r+2*s) := mul_nonneg (sq_nonneg _) (by linarith)
  linarith

theorem chargeSplit (a b : ℝ) : (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring
theorem pairField (x y : ℝ) : (x-y)^2/2-x^2/2-y^2/2 = -x*y := by ring
theorem noCharge (x y z : ℝ) : (x-y)+(y-z)+(z-x)=0 := by ring

theorem clockContrast (x y s t : ℝ) :
    (x+s*t) - (8/27)*(y+(27/8)*s*t)= x-8/27*y := by ring

theorem opticalShift (x y c : ℝ) :
    (x-c/8)-8/27*(y-7*c/8)=x-8/27*y+29*c/216 := by ring

theorem commonScale (x y s : ℝ) (h : s ≠ 0) :
    s*x/(s*y)=x/y := by rw [mul_div_mul_left _ _ h]

theorem neutralProduct (x y : ℝ) (hx : x < 0) (hy : 0 < y) :
    x*y < 0 := mul_neg_of_neg_of_pos hx hy

theorem negativeNorm (a b c : ℝ)
    (ha : a ≤ 113613891/10^9) (hb : 64419331/10^9 ≤ b)
    (hc : c ≤ 31951452/10^9) : a/4-b+c < -4/1000 := by linarith

theorem restoredFilter (a b c : ℝ)
    (ha : 147383205/10^9 ≤ a) (hb : b ≤ 63184030/10^9)
    (hc : 28474772/10^9 ≤ c) : 2/1000 < a/4-b+c := by linarith

theorem poleCancel (x y : ℝ) : x^2*y-2*x*(x*y)+x^2*y=0 := by ring
theorem scalarSource (r u v : ℝ) (hr : 0 < r)
    (hu : 4*u=3+r) (hv : 2*u^2-1 ≤ v) :
    3/4 < u ∧ 1/8 < v := by
  have h : 3/4 < u := by linarith
  exact ⟨h, by nlinarith⟩
theorem vectorSource (n t w : ℝ) (hn : 0 < n)
    (ha : 8*n ≤ 56*(t-3*n)) (hb : 8*n*w=t-3*n) : 1/56 ≤ w := by
  apply le_of_mul_le_mul_left _ hn
  linarith

theorem chargeSelection (v g : ℝ) (h : g = -g) : v*g = 0 := by
  have z : g = 0 := by linarith
  rw [z,mul_zero]

theorem winding (n w : ℝ) : (n+w)^2 - (n-w)^2 = 4*n*w := by ring
end L509
#print axioms L509.tangent
#print axioms L509.chargeBound
#print axioms L509.optimalTrial
#print axioms L509.coreSignal
#print axioms L509.templeMargin
#print axioms L509.boundVsLamb
#print axioms L509.fieldFluctuation
#print axioms L509.fluxConvolution
#print axioms L509.supportCost
#print axioms L509.surfaceMinimum
#print axioms L509.chargeSplit
#print axioms L509.pairField
#print axioms L509.noCharge
#print axioms L509.clockContrast
#print axioms L509.opticalShift
#print axioms L509.commonScale
#print axioms L509.neutralProduct
#print axioms L509.negativeNorm
#print axioms L509.restoredFilter
#print axioms L509.poleCancel
#print axioms L509.scalarSource
#print axioms L509.vectorSource
#print axioms L509.chargeSelection
#print axioms L509.winding
