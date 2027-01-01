import Mathlib

namespace L510
-- Any kernel vector and its reflection differ by a pure axial word.
theorem reflection (a : ℤ) (lo : 0 ≤ a) (hi : a < 8) (h : (2*a)%8 = 0) :
    a = 0 ∨ a = 4 := by omega

theorem noShort (a b c : ℤ) (x : a%8=0) (y : b%8=0) (z : c%8=0)
    (h : |a|+|b|+|c| < 8) : a=0 ∧ b=0 ∧ c=0 := by
  simp only [abs_eq_max_neg] at h
  omega

-- Relative to a kernel invariant under permutations, list its three orbits.
theorem orbits (w₁ w₂ w₃ : ℕ) (a : w₁=0) (b : w₂=0 ∨ w₂=3)
    (c : w₃=0 ∨ w₃=1) (closure : w₂=3 → w₃=1 → w₁ ≥ 1) :
    1+w₁+w₂+w₃=1 ∨ 1+w₁+w₂+w₃=2 ∨ 1+w₁+w₂+w₃=4 := by omega

theorem cost (n k : ℕ) (p : n*k=512) (h : k=1 ∨ k=2 ∨ k=4) :
    n=512 ∨ n=256 ∨ n=128 := by
  rcases h with rfl|rfl|rfl <;> omega

theorem face : 64+4*70*16=4544 := by norm_num

theorem character (z : ℂ) (h : z^8=1) (g : z ≠ 1) :
    1+z+z^2+z^3+z^4+z^5+z^6+z^7 = 0 := by
  apply (mul_eq_zero.mp (show (z-1)*(1+z+z^2+z^3+z^4+z^5+z^6+z^7)=0 by
    linear_combination h)).resolve_left
  exact sub_ne_zero.mpr g

theorem closePhase (z : ℂ) (h : z^8=1) (u : ℂ) : (u*z)^8=u^8 := by
  rw [mul_pow,h,mul_one]

theorem matchPowers (j s p : ℤ) (h : j+s=2*p) (q : p=4) (g : s=0) :
    j=8 := by omega

theorem extraFlight (r d m t h : ℝ) (e : 2*t*d^7*h=m*r^8) :
    (t*m)*(128*h)*d^7=64*m^2*r^8 := by
  linear_combination 64*m*e

theorem leakage (r d e : ℝ) (hr : 0 < r) :
    r*e*d^7 ≤ 64*r^8 ↔ e*d^7 ≤ 64*r^7 := by
  rw [show r*e*d^7=r*(e*d^7) by ring,show 64*r^8=r*(64*r^7) by ring]
  constructor
  · intro h
    by_contra! h1
    exact (not_lt_of_ge h) (mul_lt_mul_of_pos_left h1 hr)
  · intro h
    exact mul_le_mul_of_nonneg_left h hr.le

theorem pole (a k m r : ℝ) (u : ℝ) (eu : u=a^2*k) (ek : k=m*r^4) :
    u*k=a^2*m^2*r^8 := by rw [eu,ek]; ring

theorem halfBenchmark (t : ℚ) (h : t=1/2) :
    2*((512-4)*5/32+4*((3*t^2+9*t+8)/(16*t*(1+t)^3)))=635/4+106/27 := by
  rw [h]; norm_num

theorem unequal (a c d z : ℝ) (ha : 0≤a) (hb : a≤0.092) (hc : 0≤c)
    (hc' : c≤163) (hd : d=(3/4)^7) (hz : 0.90≤z) :
    (a*c)^2*d < 0.53*64*z := by
  have h : a*c ≤ 0.092*163 := mul_le_mul hb hc' hc (by norm_num)
  have i : 0 ≤ a*c := mul_nonneg ha hc
  rw [hd]
  nlinarith only [mul_nonneg (sub_nonneg.mpr h) (add_nonneg (by norm_num : (0:ℝ)≤0.092*163) i),hz]

theorem gradient (k : ℝ) : k^2-64*k^4/12-(k^2-k^4/12) = -63*k^4/12 := by ring

theorem cannotEqual (k : ℝ) (h : k ≠ 0) : k^2-64*k^4/12 < k^2-k^4/12 := by
  have p : 0 < k^4 := by positivity
  linarith

theorem memory (s : ℝ) (hs : 0≤s) (hi : s<1) : 0<(1-s)/(1+7*s) := by
  exact div_pos (by linarith) (by linarith)

theorem contact (a b d : ℝ) (hb : 0<b) (hd : 0<d) :
    a/(2*b)+a/(2*d)-2*a/(b+d)=a*(b-d)^2/(2*b*d*(b+d)) := by
  have h : 0 < b+d := by linarith
  field_simp
  <;> ring

theorem squaredShift (a b d : ℝ) (ha : 0<a) (hb : 0<b) (hd : 0<d) (h : b≠d) :
    0<a*(b-d)^2/(2*b*d*(b+d)) := by
  have hn := sub_ne_zero.mpr h
  positivity

theorem spectral (x : ℝ) :
    2*(1+x)^2-4*(1+x)+3-1=2*x^2 := by ring

theorem budget (n f i : ℝ) (hn : 128≤n) (hf : 0.5≤f) (hi : 4 ≤ i) :
    230<n*f*i := by
  have t : 128*0.5 ≤ n*f := mul_le_mul hn hf (by norm_num) (by linarith)
  nlinarith [mul_le_mul t hi (by norm_num) (by linarith : 0≤n*f)]

theorem independentClock (e c : ℝ) (he : e≠0) (h : e*c=0) : c=0 :=
  (mul_eq_zero.mp h).resolve_left he

end L510
#print axioms L510.reflection
#print axioms L510.noShort
#print axioms L510.orbits
#print axioms L510.cost
#print axioms L510.face
#print axioms L510.character
#print axioms L510.closePhase
#print axioms L510.matchPowers
#print axioms L510.extraFlight
#print axioms L510.leakage
#print axioms L510.pole
#print axioms L510.halfBenchmark
#print axioms L510.unequal
#print axioms L510.gradient
#print axioms L510.cannotEqual
#print axioms L510.memory
#print axioms L510.contact
#print axioms L510.squaredShift
#print axioms L510.spectral
#print axioms L510.budget
#print axioms L510.independentClock
