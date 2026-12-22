import Mathlib

namespace L410

theorem index : 8 + 2 * 35 + 2 = 80 ∧ (80 : ℕ) < 152 ∧
    (152 - 80 : ℚ) / 6 = 12 := by norm_num

theorem portal (x a b : ℝ) :
  (b - x*a)^2 + (a + x*b)^2 = (1+x^2)*(a^2+b^2) := by ring

-- H and A already divided by sqrt(1+x²). Each entry separately.
theorem clebsch (h a x : ℂ) :
  (h - 3*x*a) - (h + x*a) = x*((x*h - 3*a) - (x*h + a)) ∧
  3*(x*h+a)+(x*h-3*a)=x*(3*(h+x*a)+(h-3*x*a)) := by
  constructor <;> ring

theorem heavy (h a x : ℂ) :
  (1-x^2)*(h-x*a) = (1+x^2)*(h+x*a)-2*x*(x*h+a) ∧
  (1-x^2)*(a-x*h) = (1+x^2)*(x*h+a)-2*x*(h+x*a) := by
  constructor <;> ring

theorem propagator (s m : ℝ) (h : m-s ≠ 0) :
    1 + s/(m-s) = m/(m-s) := by
  field_simp
  <;> ring

theorem transposeLaw (h a x : ℂ) :
  (1-x^2)*(x*h-a) = 2*x*(h+x*a)-(1+x^2)*(x*h+a) := by ring

theorem traceLaw (H A x : ℝ) :
  9*(x^2*H+A)-(x^2*H+9*A) =
    x^2*(8*(H+x^2*A)+(x^2*H+A)-(x^2*H+9*A)) := by ring

-- Each pair of 2x2 minors indexed by (I,J) and (J,I).
def minor (a b c d : ℂ) := a*d - b*c
theorem compound (h i j k a b c d x : ℂ) :
    minor (x*h+a) (x*i+b) (x*j+c) (x*k+d) +
    minor (x*h-a) (x*i-b) (x*j-c) (x*k-d) -
    x^2 * (minor (h+x*a) (i+x*b) (j+x*c) (k+x*d) +
           minor (h-x*a) (i-x*b) (j-x*c) (k-x*d)) =
    2*(1-x^4)*minor a b c d := by
  unfold minor
  ring

-- General multiplicative lift (instantiate with each exterior power in
-- the operator norm). No diagonality, commutativity or normality assumed.
theorem exteriorBound {R S : Type*} [Monoid R] [NormedRing S]
    (W : R →* S) (D B T : R) (ht : ‖W T‖ = ‖W D‖) :
    ‖W (D * B * T)‖ ≤ ‖W D‖^2 * ‖W B‖ := by
  rw [map_mul, map_mul]
  calc
    _ ≤ ‖W D * W B‖ * ‖W T‖ := norm_mul_le _ _
    _ ≤ ‖W D‖ * ‖W B‖ * ‖W T‖ :=
      mul_le_mul_of_nonneg_right (norm_mul_le _ _) (norm_nonneg _)
    _ = _ := by rw [ht]; ring

theorem spectralProduct (l m d e M N : ℝ) (hM : 0 < M) (hN : 0 < N)
    (h : l*m ≤ (d*e)^2*(1/(M*N))) :
    l*m*M*N ≤ (d*e)^2 := by
  rw [mul_assoc (l*m) M N]
  apply (le_div_iff₀ (mul_pos hM hN)).mp
  simpa only [← mul_div_assoc, mul_one] using h

#print axioms index
#print axioms portal
#print axioms clebsch
#print axioms heavy
#print axioms propagator
#print axioms transposeLaw
#print axioms traceLaw
#print axioms compound
#print axioms exteriorBound
#print axioms spectralProduct
end L410
