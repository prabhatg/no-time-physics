import Mathlib
namespace L439

-- Completion of the square fixes the energy of a settled record.
theorem cost (n q : ℝ) (hn : 0 < n) :
    n*q^2/4 - q = n*(q-2/n)^2/4 - 1/n := by
  field_simp <;> ring

theorem minimum (n q : ℝ) (hn : 0 < n) :
    -(1/n) ≤ n*q^2/4 - q := by
  rw [cost n q hn]
  have a := mul_nonneg hn.le (sq_nonneg (q-2/n))
  linarith

theorem twice (k r : ℝ) (hk : 0 < k) (hr : 0 < r) :
    -(2*k)/r < -k/r := by
  apply (div_lt_div_iff_of_pos_right hr).mpr
  linarith

theorem balance (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    -(b-a)/a^2 + (1/a-1/b) + (b-a)^2/(a^2*b) = 0 := by
  field_simp <;> ring

theorem loss (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (h : a ≠ b) :
    0 < (b-a)^2/(a^2*b) := by
  exact div_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr (Ne.symm h))) (by positivity)

theorem boost (x y u v : ℝ) : (x+u+v)-(y+u+v) = x-y := by ring
theorem reaction (x y j : ℝ) : (x+j)+(y-j) = x+y := by ring

theorem work (a b m : ℝ) (hm : 0 < m) :
    (b^2-a^2)/(2*m) = (b-a)*((b+a)/(2*m)) := by
  field_simp <;> ring

theorem torque (x y k : ℝ) : x*(k*y)-y*(k*x) = 0 := by ring

theorem radial (x y u v a b : ℝ) (ha : x^2+y^2 = a^2) (hb : u^2+v^2 = b^2) :
    (u+x)*(u-x)+(v+y)*(v-y) = (b-a)*(b+a) := by
  linear_combination hb - ha

theorem reversible (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    -(b-a)/(a*b)+(1/a-1/b) = 0 := by
  field_simp <;> ring

theorem area (n t : ℝ) (h : 0 < n) : t*n/n^2 = t/n := by
  field_simp
  ring

theorem series (x y : ℝ) : x^2/4 + y^2/4 - (x+y)^2/8 = (x-y)^2/8 := by ring

theorem zeroRecord (k : ℝ) (hk : 0 < k) : 0*k ≠ k := by
  rw [zero_mul]
  exact ne_of_lt hk

theorem reject (y z s : ℝ) (hs : 0 < s) :
    5 < (z-y)/s ↔ y+5*s < z := by
  rw [lt_div_iff₀ hs]
  constructor <;> intro h <;> linarith
theorem groundedMinor (a b s t u v : ℝ) :
    2*b*(s+u-a)-(s+b-t)*(u+b-v) =
    b*(s+t+u+v-2*a-b)-(s-t)*(u-v) := by ring

theorem diagonal (a b : ℝ) (ha : 0 < a) (hb : 0 < b)
    (p : 0 ≤ b*(4-2*a-b)) (q : 0 ≤ a*(4-2*b-a)) : a+b ≤ 8/3 := by
  have r := nonneg_of_mul_nonneg_right p hb
  have s := nonneg_of_mul_nonneg_right q ha
  linarith

theorem squareImpossible (d : ℝ) (hp : 0 < d) (he : d^2 = 2)
    (h : 0 ≤ d*(4-2*d-d)) : False := by
  have r := diagonal d d hp hp h h
  nlinarith

theorem volumeClock (n t : ℝ) (h : 0 < n) : t*n/n^3 = t/n^2 := by
  field_simp <;> ring

end L439
#print axioms L439.cost
#print axioms L439.minimum
#print axioms L439.twice
#print axioms L439.balance
#print axioms L439.loss
#print axioms L439.boost
#print axioms L439.reaction
#print axioms L439.work
#print axioms L439.torque
#print axioms L439.radial
#print axioms L439.reversible
#print axioms L439.area
#print axioms L439.series
#print axioms L439.zeroRecord
#print axioms L439.reject
#print axioms L439.groundedMinor
#print axioms L439.diagonal
#print axioms L439.squareImpossible
#print axioms L439.volumeClock
