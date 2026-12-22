import Mathlib

namespace L407

-- Spin(10) index in the convention T(10)=1.
theorem budget (S : ℝ) :
    0 < 11 / 3 * (8:ℝ) - 2 / 3 * (3*2) - S / 6 ↔ S < 152 := by
  constructor <;> intro h <;> linarith

-- r=1 mod 6, d positive odd. The other sign of d is a convention.
theorem shifted (r d : ℤ) (hc : r % 6 = 1) (hd : 0 < d)
    (ho : d % 2 = 1) (hne : r ≠ d) : 29 ≤ 3*d^2 + 2*r^2 := by
  by_cases h : d = 1
  · have hr : r ≤ -5 ∨ 5 ≤ r := by omega
    rcases hr with h1 | h1 <;> nlinarith
  · have hd3 : 3 ≤ d := by omega
    have hr : r ≤ -1 ∨ 1 ≤ r := by omega
    rcases hr with h1 | h1 <;> nlinarith

theorem absDistinct (r d : ℤ) (hc : r % 6 = 1) (hd : 0 < d)
    (cop : IsCoprime r d) (hne : r ≠ d) : |r| ≠ d := by
  intro h
  rcases le_total 0 r with hpos | hneg
  · rw [abs_of_nonneg hpos] at h
    exact hne h
  · rw [abs_of_nonpos hneg] at h
    obtain ⟨a,b,hab⟩ := cop
    have hp : (b-a)*d = 1 := by rw [← h] at hab ⊢; nlinarith
    have hd1 : 1 < d := by omega
    rcases lt_or_ge (b-a) 1 with hlt | hge
    · have : b-a ≤ 0 := by omega
      nlinarith
    · nlinarith

-- The Weyl orbit count and the trace normalization enter as hypotheses.
theorem shiftedCost (r d k : ℤ) (S : ℝ) (hc : r % 6 = 1) (hd : 0 < d)
    (ho : d % 2 = 1) (hne : r ≠ d) (hk : k ≠ 0)
    (trace : 320 * ((k:ℝ)^2 * (3*(d:ℝ)^2+2*(r:ℝ)^2)/4) ≤ 10*S) :
    232 ≤ S := by
  have hs : (29:ℝ) ≤ 3*(d:ℝ)^2+2*(r:ℝ)^2 := by exact_mod_cast shifted r d hc hd ho hne
  have hk' : 1 ≤ k^2 := by
    have h : k ≤ -1 ∨ 1 ≤ k := by omega
    rcases h with h1 | h1 <;> nlinarith
  have hkr : (1:ℝ) ≤ (k:ℝ)^2 := by exact_mod_cast hk'
  have := mul_le_mul hkr hs (by norm_num : (0:ℝ) ≤ 29) (sq_nonneg _)
  linarith

theorem neutral (r d k : ℤ) (S : ℝ) (hc : r % 6 = 1) (hd : 0 < d)
    (ho : d % 2 = 1) (hk : k ≠ 0) (af : S < 152)
    (trace : r ≠ d → 320 * ((k:ℝ)^2 * (3*(d:ℝ)^2+2*(r:ℝ)^2)/4) ≤ 10*S) :
    r = d := by
  by_contra h
  have := shiftedCost r d k S hc hd ho h hk (trace h)
  linarith

theorem centerParity (a b : ℤ) (ha : (3*a+2*b)%2=0)
    (hb : (a-b)%2=0) : a%2=0 ∧ b%2=0 := by omega

theorem orbitCost (a b S : ℝ) (ha : 2 ≤ a) (hb : 2 ≤ b)
    (trace : 32*(3*a^2+2*b^2) + 320*(2*(a-1)^2+a^2+2*b^2) ≤ 10*S) :
    512 ≤ S := by nlinarith

theorem sharpCost (D C S : ℝ) (dim : 2772 ≤ D) (cas : 30 ≤ C)
    (h : 2*D*C ≤ 45*S) : 3696 ≤ S := by
  have := mul_le_mul dim cas (by norm_num : (0:ℝ) ≤ 30) (by linarith : 0 ≤ D)
  linarith

theorem squareVacuum (x y z : ℝ) : 0 ≤ x^2+y^2+z^2 := by positivity

theorem running (u t b1 b2 b3 : ℝ) :
    (b1-b2)*((u+b3*t)-(u+b2*t)) - (b3-b2)*((u+b1*t)-(u+b2*t)) = 0 := by ring

theorem primitive (r d : ℤ) (hd : 0 < d) (h : r = d) (cop : IsCoprime r d) : d = 1 := by
  obtain ⟨a,b,hab⟩ := cop
  rw [h] at hab
  by_contra hn
  have hd1 : 1 < d := by omega
  rcases lt_or_ge (a+b) 1 with hlt | hge
  · have : a+b ≤ 0 := by omega
    nlinarith
  · nlinarith

end L407
#print axioms L407.budget
#print axioms L407.shifted
#print axioms L407.absDistinct
#print axioms L407.shiftedCost
#print axioms L407.neutral
#print axioms L407.centerParity
#print axioms L407.orbitCost
#print axioms L407.sharpCost
#print axioms L407.squareVacuum
#print axioms L407.running
#print axioms L407.primitive
