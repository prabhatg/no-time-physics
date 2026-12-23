import Mathlib
namespace L430

theorem decodeTrace (x y z a b c m : ℝ)
    (h1 : a^2 + b^2 + c^2 ≤ 1)
    (h2 : x^2 + y^2 + z^2 ≤ m^2) (hm : 0 ≤ m) :
    a*x + b*y + c*z ≤ m := by
  have h := mul_le_mul_of_nonneg_right h1 (sq_nonneg m)
  by_cases he : m = 0
  · subst m
    have hx : x = 0 := by nlinarith [sq_nonneg y, sq_nonneg z]
    have hy : y = 0 := by nlinarith [sq_nonneg x, sq_nonneg z]
    have hz : z = 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
    rw [hx,hy,hz]; norm_num
  · have hp : 0 < m := lt_of_le_of_ne hm (Ne.symm he)
    apply le_of_mul_le_mul_left _ hp
    nlinarith only [h,h2,sq_nonneg (m*a-x),sq_nonneg (m*b-y),sq_nonneg (m*c-z)]

theorem traceSum {I : Type*} (s : Finset I) (cost bound : I → ℝ)
    (h : ∀ i ∈ s, cost i ≤ bound i) (u : ℝ)
    (hu : 3*u = ∑ i ∈ s, cost i) (hb : ∑ i ∈ s, bound i = 1) :
    u ≤ 1/3 := by linarith [Finset.sum_le_sum h]

theorem response (t x : ℝ) : (t+x + (t-x))/2 = t := by ring

theorem arrow (t x : ℝ) (h : |x| ≤ t) : 0 ≤ t+x := by
  linarith [(abs_le.mp h).1]

theorem radialInversion (t r : ℝ) (hr : 0 < r) :
    t+2*((r-t)^2/(4*r)) = (r^2+t^2)/(2*r) := by
  field_simp
  <;> ring

theorem boundaryIntegral (q : ℝ) :
    ((1/2 - q) - (q^2/2 - q*q))/2 = (1-q)^2/4 := by ring

theorem angular (h q : ℝ) (hp : 0 < h) (ht : h ≤ 1)
    (hq : 0 ≤ q) (hh : q ≤ h) :
    (h-q)^2/(4*h) ≤ (1-q)^2/4 := by
  have ha : 0 ≤ (1-h)*(h-q^2) := by
    apply mul_nonneg
    · linarith
    · nlinarith [mul_nonneg hq (show 0 ≤ 1-q by linarith)]
  apply (div_le_iff₀ (by positivity : 0 < 4*h)).mpr
  linarith only [ha]

theorem exposure (r t : ℝ) (hr : 0 < r) :
    r*((1-t/r)^2/4) = (r-t)^2/(4*r) := by
  field_simp
  <;> ring

theorem boosted (u : ℝ) (hu : 0 < u) :
    let r := (u+1/u)/2
    let t := (u-1/u)/2
    r^2-t^2 = 1 ∧ (r-t)^2/(4*r) = 1/(2*u*(u^2+1)) := by
  dsimp only
  constructor
  · field_simp
    <;> ring
  · have hn : u+1/u ≠ 0 := by positivity
    field_simp
    <;> ring

theorem clockLoop (t : ℝ) (h : 0 < t) :
    t^2-t^2=0 ∧ (t+t)^2-(t-t)^2 > 0 := by
  constructor
  · ring
  · nlinarith [sq_pos_of_pos h]

theorem restOnly (v : ℝ) (h : 2*v = 4*v) : v = 0 := by linarith

theorem variance (t r : ℝ) :
    (t^2-r^2)/4 = ((t+r)/2)*((t-r)/2) := by ring

theorem crossed (x y z : ℝ) (ha : (x-1)^2+y^2 ≤ (z-1)^2)
    (hb : (x+1)^2+y^2 ≤ (z-1)^2) (hz : 1 ≤ z) (h : z ≤ 2) :
    z = 2 ∧ x = 0 ∧ y = 0 := by
  have ht : z = 2 := by nlinarith [sq_nonneg x,sq_nonneg y]
  subst z
  have hx : x = 0 := by nlinarith [sq_nonneg x,sq_nonneg y]
  have hy : y = 0 := by nlinarith [sq_nonneg x]
  exact ⟨rfl,hx,hy⟩

theorem noLeast : (1:ℝ)^2 > ((5:ℝ)/2-2)^2 := by norm_num

end L430
#print axioms L430.decodeTrace
#print axioms L430.traceSum
#print axioms L430.response
#print axioms L430.arrow
#print axioms L430.radialInversion
#print axioms L430.boundaryIntegral
#print axioms L430.angular
#print axioms L430.exposure
#print axioms L430.boosted
#print axioms L430.clockLoop
#print axioms L430.restOnly
#print axioms L430.variance
#print axioms L430.crossed
#print axioms L430.noLeast
