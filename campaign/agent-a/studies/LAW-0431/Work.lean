import Mathlib
namespace L431

theorem repeatFloor {I : Type*} (s : Finset I) (x : I → ℝ)
    (m a : ℝ) (hm : (s.card : ℝ) = m) (hs : ∑ i ∈ s, x i = m*a) :
    m*a^2 ≤ ∑ i ∈ s, (x i)^2 := by
  have h : 0 ≤ ∑ i ∈ s, ((x i)^2 - (2*a)*x i + a^2) := by
    apply Finset.sum_nonneg
    intro i _
    nlinarith [sq_nonneg (x i - a)]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hs,
    Finset.sum_const, nsmul_eq_mul, hm] at h
  linarith

theorem select (m : ℕ) (l : ℝ) (hm : 2 ≤ m) (hne : m ≠ 4)
    (hl : 0 < l) (hh : 9*l < 1) :
    4*l < (4/(m:ℝ)-1)^2 + l*m := by
  by_cases h : m ≤ 3
  · interval_cases m <;> norm_num <;> linarith
  · have hb : (5:ℝ) ≤ m := by exact_mod_cast (show 5 ≤ m by omega)
    nlinarith [sq_nonneg (4/(m:ℝ)-1)]

theorem stepDown (m : ℝ) (hm : 5 ≤ m) :
    (m-4)*(m-1) - (m-5)*m = 4 := by ring

theorem gapThreshold (c l : ℝ) (hc : 0 < c) (hl : 9*l < c) :
    1-c+4*l < 1-c+c/9+3*l := by linarith

theorem shell (n : ℝ) :
    (n+1)*(n+2)*(n+3)/6 - n*(n+1)*(n+2)/6 = (n+1)*(n+2)/2 := by ring

theorem diamond (n : ℝ) :
    (n+1)*(n+2)*(n+3)*(n+4)/24 - n*(n+1)*(n+2)*(n+3)/24 =
    (n+1)*(n+2)*(n+3)/6 := by ring

theorem fourBall (r : ℝ) :
    ((10*r^3+15*r^2+11*r+3)/3) -
    ((10*(r-1)^3+15*(r-1)^2+11*(r-1)+3)/3) = 10*r^2+2 := by ring

theorem phase (x y z : ℝ) :
    (x+y+z)^2+(x-y-z)^2+(-x+y-z)^2+(-x-y+z)^2 =
    4*(x^2+y^2+z^2) := by ring

theorem speed (x y z : ℝ) (r : ℝ) (hr : r^2 = 3) :
    ((x+y+z)/r)^2 = (x+y+z)^2/3 := by rw [div_pow, hr]

theorem polynomial (x q : ℝ) (hx : x ≠ 0) :
    x^4 - 2*q*x^2 + 1 = x^2*(x^2 + 1/x^2 - 2*q) := by
  field_simp
  <;> ring

theorem pathReturn (v : ℝ) :
    3*((2:ℝ)/27 + 2*v^2/27) = (2:ℝ)/9*(1+v^2) := by ring

theorem visibility (d v : ℝ) (h : d^2 + v^2 ≤ 1) :
    2/9*(1+v^2) ≤ (4-2*d^2)/9 := by linarith

theorem drift (n b : ℝ) :
    (n+1)/2 + 3/8*(1-(-1/3)*b) - (n/2 + 3/8*(1-b)) =
      1/2 + b/2 := by ring

theorem overflow (r : ℝ) (h : 1 ≤ r) :
    (r+1)^4 > r^4 := by nlinarith [sq_nonneg r, mul_nonneg (sq_nonneg r) (show 0 ≤ r by linarith)]

end L431
#print axioms L431.repeatFloor
#print axioms L431.select
#print axioms L431.stepDown
#print axioms L431.gapThreshold
#print axioms L431.shell
#print axioms L431.diamond
#print axioms L431.fourBall
#print axioms L431.phase
#print axioms L431.speed
#print axioms L431.polynomial
#print axioms L431.pathReturn
#print axioms L431.visibility
#print axioms L431.drift
#print axioms L431.overflow
