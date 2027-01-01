import Mathlib

namespace L511

theorem normalized (j b h s g : ℝ) (hb : 0 < b) (h₁ : j^2 ≤ 2*b*s)
    (h₂ : s ≤ h) (hg : h*g = s) :
    j^2 ≤ 2*b*h*g ∧ 2*b*h*g ≤ 2*b*h := by
  rw [mul_assoc (2*b),hg]
  exact ⟨h₁, mul_le_mul_of_nonneg_left h₂ (by positivity)⟩

theorem weight (q v δ : ℝ) (h : δ ≤ |q|) :
    δ * (|q| * v^2) ≤ q^2*v^2 := by
  have z := mul_le_mul_of_nonneg_right h (by positivity : 0 ≤ |q| * v^2)
  rwa [← mul_assoc |q| |q|, ← pow_two, sq_abs] at z

theorem sumWeight (N : ℕ) (q w : Fin N → ℝ) (δ : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hq : ∀ i, q i = 0 ∨ δ ≤ |q i|) :
    δ * (∑ i, |q i| * w i) ≤ ∑ i, (q i)^2 * w i := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rcases hq i with hz | hb
  · simp [hz]
  have t := mul_le_mul_of_nonneg_right hb (mul_nonneg (abs_nonneg (q i)) (hw i))
  rwa [← mul_assoc |q i| |q i|, ← pow_two, sq_abs] at t

theorem leakage (r δ j a b l s h : ℝ) (ha : r*δ*|j| ≤ a)
    (hb : a ≤ (b+l)*s) (hc : s ≤ h) (hn : 0 ≤ b+l) :
    r*δ*|j| ≤ (b+l)*h :=
  ha.trans (hb.trans (mul_le_mul_of_nonneg_left hc hn))

theorem suppressed (r δ j b l h c : ℝ) (hr : 0 < r) (hd : 0 < δ)
    (hc : 0 < c) (hb : 0 < b) (he : c^2=2*b*h)
    (k : r*δ*|j| ≤ (b+l)*h) :
    |j|/c ≤ (b+l)*c/(2*b*r*δ) := by
  apply (div_le_div_iff₀ hc (by positivity)).mpr
  have z := mul_le_mul_of_nonneg_left k (by positivity : 0 ≤ 2*b)
  rw [mul_assoc (b+l), ← pow_two, he]
  nlinarith only [z]

theorem power (c C r : ℝ) (h : c=C*r^4) (hr : r ≠ 0) :
    c/r=C*r^3 := by rw [h]; field_simp <;> ring

theorem returnPower (r : ℝ) :
    r^8=(r^4)^2 := by ring

theorem wilson (x y z : ℝ) :
    (2*x-x^2)+(2*y-y^2)+(2*z-z^2)+(x+y+z)^2 =
    2*(x+y+z)+2*(x*y+y*z+z*x) := by ring

theorem uniqueMinimum (x y z : ℝ) (a : 0 ≤ x) (b : 0 ≤ y) (c : 0 ≤ z)
    (e : 2*(x+y+z)+2*(x*y+y*z+z*x) = 0) : x=0 ∧ y=0 ∧ z=0 := by
  have g : 0 ≤ x*y+y*z+z*x := by positivity
  exact ⟨by linarith,by linarith,by linarith⟩

theorem doubled (u v : ℝ) : (u+v)^2+(u-v)^2=2*(u^2+v^2) := by ring

theorem evenPath (x r : ℝ) :
    (-x)*((-x)^2-2*r^2) = -(x*(x^2-2*r^2)) := by ring

theorem residue (z f j k : ℝ) (hj : j=z*f) (hk : k=z*f^2) :
    j^2=z*k := by rw [hj,hk]; ring

theorem normBudget (d z : ℝ) (h : (1+d)*z=1) :
    z+d*z=1 := by linarith

theorem balance (d z : ℝ) (hd : 0 < d) (hz : 0 < z) (h : (1+d)*z=1) :
    z < 1 := by nlinarith

theorem evenGauge (r : ℝ) : ((r^4)^2)^2 = r^16 := by ring

theorem speedCost (a r : ℝ) : (a*r^16)^2=a^2*r^24*r^8 := by ring

theorem ratios (s t r : ℝ) (hr : r ≠ 0) (ht : t ≠ 0) :
    (s*r)/(t*r)=s/t := by field_simp <;> ring

theorem overlap (p q h : ℝ) (hp : 0 < p) (h1 : q ≤ p)
    (h2 : h^2*p=q) : h ≤ 1 := by
  by_contra! k
  have a : 1 < h^2 := by nlinarith
  nlinarith [mul_lt_mul_of_pos_right a hp]

theorem coherent (p q h : ℝ) (e : h^2*p=q) (hq : q ≤ 1)
    (hh : 1.04 ≤ h) (hp : 0 ≤ p) : 1.0816*p ≤ 1 := by
  have a : 1.0816 ≤ h^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right a hp]

theorem hyperfine (f g : ℚ) (hf : f=1) (hg : g=1) :
    g^2/3+f/4=7/12 := by rw [hf,hg]; norm_num

theorem hyperfineBound (f g : ℝ) (hf : f ≤ 0.01) (hg : |g| ≤ 1.01) :
    g^2/3+f/4 < 0.343 := by
  rw [abs_le] at hg
  nlinarith [mul_nonneg (sub_nonneg.mpr hg.1) (sub_nonneg.mpr hg.2)]

theorem lost (f g : ℝ) (hf : f=0) (hg : g=1) :
    (7:ℝ)/12-(g^2/3+f/4)=1/4 := by rw [hf,hg]; norm_num

theorem loopControl (x y : ℝ) (a : x ≠ 0) (b : y ≠ 0) :
    (x/y)*(y/x)=1 := by field_simp

theorem chargeFactor (c j f z b t : ℝ) (e : j=z*f) (g : t*c=b*z*f^2) :
    b*j^2=t*z*c := by rw [e]; linear_combination -z*g

theorem contrast (F A D : ℝ) (a : 0 < A) (d : 0 < D) (h : F*(A+D)=A) :
    F < 1 := by
  by_contra! k
  nlinarith [mul_le_mul_of_nonneg_right k (by linarith : 0 ≤ A+D)]

theorem doublet (x d : ℝ) : (x+d)*(x-d)=x^2-d^2 := by ring

theorem parityCost (n k : ℝ) (hn : 1 ≤ n) (hk : 0 < k) :
    0 < 2*n*k^3 := by
  have : 0 < n := by linarith
  positivity

theorem clock_current (b t z f j k : ℝ)
    (hb : b ≠ 0) (ht : t ≠ 0) (hk : k ≠ 0)
    (hop : t*k=b*z*f^2) (pair : j=z*f) :
    j^2/k = z*t/b := by
  apply (div_eq_div_iff hk hb).mpr
  rw [pair]
  linear_combination -z*hop

theorem spectralBounds (b A L U P : ℝ) (l : L*P ≤ A) (u : A ≤ U*P) :
    L*(2*b^2*P) ≤ 2*b^2*A ∧ 2*b^2*A ≤ U*(2*b^2*P) := by
  constructor
  · nlinarith only [mul_le_mul_of_nonneg_left l (sq_nonneg b)]
  · nlinarith only [mul_le_mul_of_nonneg_left u (sq_nonneg b)]

theorem scaleConflict (n : ℕ) (h : 0 < n) :
    2*n < 2*(4*n) := by omega

end L511
#print axioms L511.normalized
#print axioms L511.weight
#print axioms L511.sumWeight
#print axioms L511.leakage
#print axioms L511.suppressed
#print axioms L511.power
#print axioms L511.returnPower
#print axioms L511.wilson
#print axioms L511.uniqueMinimum
#print axioms L511.doubled
#print axioms L511.evenPath
#print axioms L511.residue
#print axioms L511.normBudget
#print axioms L511.balance
#print axioms L511.evenGauge
#print axioms L511.speedCost
#print axioms L511.ratios
#print axioms L511.overlap
#print axioms L511.coherent
#print axioms L511.hyperfine
#print axioms L511.hyperfineBound
#print axioms L511.lost
#print axioms L511.loopControl
#print axioms L511.chargeFactor
#print axioms L511.contrast
#print axioms L511.doublet
#print axioms L511.parityCost
#print axioms L511.clock_current
#print axioms L511.spectralBounds
#print axioms L511.scaleConflict
