import Mathlib

namespace L491
variable (x y a b c d f m r u v : ℝ)

theorem changeUnits (h : a + b ≠ 0) (k : r ≠ 0) :
    r*a/(r*a+r*b) = a/(a+b) := by
  rw [← mul_add]
  field_simp
  ring

theorem oneStop (h : r + a*(1-x)+b*(1-y) ≠ 0)
    (p : (r+a+b)*u = r+(a*x+b*y)*u) :
    u = r/(r+a*(1-x)+b*(1-y)) := by
  apply (eq_div_iff h).2
  linear_combination p

theorem memory (g : ℕ → ℝ) (start : g 0 = 1)
    (step : ∀ k, g (k+1) = g k * r) (n : ℕ) : g n = r^n := by
  induction n with
  | zero => simp [start]
  | succ n ih => rw [step, ih, pow_succ]

theorem envelope (h : 0 ≤ x) (n : ℕ) : 1 + (n : ℝ)*x ≤ (1+x)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have z := mul_le_mul_of_nonneg_right ih (show 0 ≤ 1+x by linarith)
    nlinarith [show 0 ≤ (n : ℝ)*x^2 by positivity]

theorem oneStopLargest (h : 0 ≤ x) (n : ℕ) :
    1/(1+x)^n ≤ 1/(1+(n : ℝ)*x) := by
  exact one_div_le_one_div_of_le (by positivity) (envelope x h n)

theorem halfAngle (p : c^2+d^2=1) (k : d ≠ 0) (j : 1+c ≠ 0) :
    (1-c)/d=d/(1+c) := by
  rw [div_eq_div_iff k j]
  nlinarith

theorem overlap (p : b ≤ a) :
    (a-f*b)+(b-f*b) = (1-f)*(a+b)+f*|a-b| := by
  rw [abs_of_nonneg (sub_nonneg.mpr p)]
  ring

theorem sharedPhase (z : ℂ) :
    (z^2-1)-2*(z-1)=(z-1)^2 := by ring

theorem sharedFrequency :
    (a-m)+(b-m)+2*m*c = a+b-2*m*(1-c) := by ring

theorem sumLoss (p : c^2+d^2=1) :
    (a+b-2*m)*(1-c)+m*(1-(c^2-d^2)) =
    (a+b)*(1-c)+2*m*c*(1-c) := by
  linear_combination m*p

theorem sumFloor (p : 0 ≤ m) (q : 0 ≤ c) (s : c ≤ 1) :
    (a+b)*(1-c) ≤ (a+b)*(1-c)+2*m*c*(1-c) := by
  have hc : 0 ≤ 1-c := by linarith
  exact le_add_of_nonneg_right (by positivity)

theorem splitTest (p : 0 < m) (q : c < 1) :
    a+b-2*m*(1-c) < a+b := by
  have h := mul_pos p (sub_pos.mpr q)
  linarith

theorem independentMix (p : 0 ≤ x) (q : 0 ≤ a) :
    (1+a*x)/(((1+a*x)^2+x^2)*(1+a*x)) = 1/((1+a*x)^2+x^2) := by
  field_simp
  ring

theorem positiveExcess (p : 0 < x) (q : x < 1) (s : 0 < a) :
    (1+a*x)*(1+x^2) < (1+a*x)^2+x^2 := by
  have h : 0 < a*x*(1-x^2+a*x) := by
    have hx : 0 < 1-x^2 := by nlinarith
    positivity
  linarith

theorem sharedBest (p : 0 ≤ x) (q : 0 ≤ a) (s : f ≤ 1) :
    1 ≤ 1+(1-f)*a*x := by
  have h := sub_nonneg.mpr s
  exact le_add_of_nonneg_right (by positivity)

theorem chargeSwap (p : 0 < a) :
    1/(1+a)^2 < 1 := by
  rw [div_lt_iff₀ (by positivity)]
  nlinarith

theorem contrastFloor (p : -a ≤ x) (q : 0 ≤ r) (s : r ≤ 1) (t : 0 ≤ a) :
    -a ≤ r*x := by nlinarith

theorem curvature (p : |a+b-2*c| ≤ m*x^2) (i : |u-a| ≤ d)
    (j : |v-b| ≤ d) (k : |r-c| ≤ d) : |u+v-2*r| ≤ m*x^2+4*d := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem activity (p : (r-a)^2+1 ≤ r^2) : 1+a^2 ≤ 2*a*r := by
  nlinarith

theorem activitySharp (p : (r-a)^2+1 = r^2) : 1+a^2 = 2*a*r := by
  nlinarith

theorem minority (h : 0 ≤ a) (i : a ≤ 1) (j : u ≤ x) (k : v ≤ y)
    (p : x < y) :
    (a*u+(1-a)*v-x)/(y-x) ≤ 1-a := by
  rw [div_le_iff₀ (by linarith : 0 < y-x)]
  have t := mul_le_mul_of_nonneg_left j h
  have s := mul_le_mul_of_nonneg_left k (sub_nonneg.mpr i)
  linarith

theorem binBias (p : 0 ≤ a) (q : 0 ≤ r) (s : r ≤ 1)
    (k : -a ≤ x) (j : -1 ≤ y) :
    -(a+(1-a)*r) ≤ (1-r)*x+r*y := by
  have v := mul_le_mul_of_nonneg_left k (sub_nonneg.mpr s)
  have u := mul_le_mul_of_nonneg_left j q
  linarith

theorem higherHarmonic (z : ℂ) (h : z^2-1 = 2*(z-1)) : z = 1 := by
  have p : (z-1)^2 = 0 := by rw [← sharedPhase, h, sub_self]
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp p)

theorem exchangeConversion (ab ac bc abc h k : ℝ)
    (p : c+ac+bc+abc=2*r) :
    h*(a+b+ac+bc)+(h*(a+b+c+abc)+k*ab) =
      2*r*h+2*(a+b)*h+k*ab := by
  linear_combination h*p

theorem totalFloor (ab ac bc abc h k : ℝ)
    (p : c+ac+bc+abc=2*r)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : 0 ≤ ab)
    (hh : 0 ≤ h) (hk : 0 ≤ k) :
    2*r*h ≤ h*(a+b+ac+bc)+(h*(a+b+c+abc)+k*ab) := by
  rw [exchangeConversion a b c r ab ac bc abc h k p]
  have i : 0 ≤ 2*(a+b)*h := by positivity
  have j : 0 ≤ k*ab := by positivity
  linarith

theorem jointCeiling (p : 0 ≤ x) (q : 0 ≤ y)
    (s : a ≤ x+y) (h : 0 ≤ a) :
    1/(1+x)*(1/(1+y)) ≤ 1/(1+a) := by
  rw [div_mul_div_comm, one_mul]
  apply one_div_le_one_div_of_le (by positivity)
  nlinarith

end L491
#print axioms L491.changeUnits
#print axioms L491.oneStop
#print axioms L491.memory
#print axioms L491.envelope
#print axioms L491.oneStopLargest
#print axioms L491.halfAngle
#print axioms L491.overlap
#print axioms L491.sharedPhase
#print axioms L491.sharedFrequency
#print axioms L491.sumLoss
#print axioms L491.sumFloor
#print axioms L491.splitTest
#print axioms L491.independentMix
#print axioms L491.positiveExcess
#print axioms L491.sharedBest
#print axioms L491.chargeSwap
#print axioms L491.contrastFloor
#print axioms L491.curvature
#print axioms L491.activity
#print axioms L491.activitySharp
#print axioms L491.minority
#print axioms L491.binBias
#print axioms L491.higherHarmonic
#print axioms L491.exchangeConversion
#print axioms L491.totalFloor
#print axioms L491.jointCeiling
