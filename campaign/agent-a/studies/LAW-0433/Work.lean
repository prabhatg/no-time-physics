import Mathlib
namespace L433

-- Abstract input: boundary uniqueness of a positive-frequency function on a ray.
def Unique (f : ℝ → ℂ) : Prop :=
  ∀ l u : ℝ, l < u → (∀ x, l < x → x < u → f x = 0) → ∀ x, f x = 0

theorem rectangle (f : ℝ → ℝ → ℂ)
    (row : ∀ y, Unique (fun x => f x y))
    (col : ∀ x, Unique (f x))
    (b : ℝ) (zero : ∀ x y, b < x → y < -b → f x y = 0) :
    f 0 0 = 0 := by
  have hz : ∀ y, y < -b → f 0 y = 0 := by
    intro y hy
    exact row y b (b+1) (by linarith) (fun x hx _ => zero x y hx hy) 0
  exact col 0 (-b-1) (-b) (by linarith) (fun y _ hy => hz y hy) 0

theorem cylinder (f : ℝ → ℝ → ℂ)
    (row : ∀ y, Unique (fun x => f x y)) (col : ∀ x, Unique (f x))
    (b : ℝ) (mass : f 0 0 ≠ 0) :
    ∃ x y, b < x ∧ y < -b ∧ f x y ≠ 0 := by
  by_contra! h
  exact mass (rectangle f row col b h)

theorem splitFilter (u v w : ℝ) (hu : 0 ≤ u) (hv : 0 < v) (hw : v < w) :
    w - (-u) > v := by linarith

theorem opposite (x y b u v : ℝ) (hx : b < x) (hy : y < -b)
    (hu : -b ≤ u) (hv : v ≤ b) : 0 < x+u ∧ y+v < 0 := by
  constructor <;> linarith

theorem hyperbola (a x : ℝ) (ha : 0 < a) (hx : a ≤ x) (hh : x ≤ 4*a) :
    a ≤ (2*a)^2 / x ∧ (2*a)^2 / x ≤ 4*a := by
  have hp : 0 < x := by linarith
  constructor
  · apply (le_div_iff₀ hp).mpr
    nlinarith [mul_le_mul_of_nonneg_left hh ha.le]
  · apply (div_le_iff₀ hp).mpr
    nlinarith [mul_le_mul_of_nonneg_left hx ha.le]

theorem upperHalf (b x y : ℝ) (hb : 0 < b) (hy : 0 < y) :
    0 < b^2*y/(x^2+y^2) := by positivity

theorem rankTwo (r : ℕ) (hs : 2 ≤ r) (h : ¬ 3 ≤ r) :
    r = 2 ∧ r*r-1 = 3 := by
  have hr : r = 2 := by omega
  subst r
  decide

theorem squareChoice (n : ℕ) (h : n*n = 10 ∨ n*n = 16 ∨ n*n = 28) :
    n = 4 := by
  by_cases h6 : 6 ≤ n
  · have h36 := Nat.mul_le_mul h6 h6
    omega
  · have h5 : n ≤ 5 := by omega
    interval_cases n <;> norm_num at *

theorem det (t x y z : ℝ) :
    (t+z)*(t-z)-(x^2+y^2) = t^2-(x^2+y^2+z^2) := by ring

theorem noFaster (r t : ℝ) (hr : 0 ≤ r) (ht : 0 ≤ t) (h : 0 ≤ t^2-r^2) :
    r ≤ t := by nlinarith

theorem passive (r t : ℝ) (h : r > t) : t - r < 0 := by linarith

theorem radar (t r : ℝ) :
    ((t+r)+(t-r))/2=t ∧ ((t+r)-(t-r))/2=r := by
  constructor <;> ring

theorem scaling (k t x y z : ℝ) :
    (k*t)^2-((k*x)^2+(k*y)^2+(k*z)^2) =
      k^2*(t^2-(x^2+y^2+z^2)) := by ring

theorem relay (a b r s c : ℝ) (h1 : r ≤ c*a) (h2 : s ≤ c*b) :
    r+s ≤ c*(a+b) := by linarith

end L433
#print axioms L433.rectangle
#print axioms L433.cylinder
#print axioms L433.splitFilter
#print axioms L433.opposite
#print axioms L433.hyperbola
#print axioms L433.upperHalf
#print axioms L433.rankTwo
#print axioms L433.squareChoice
#print axioms L433.det
#print axioms L433.noFaster
#print axioms L433.passive
#print axioms L433.radar
#print axioms L433.scaling
#print axioms L433.relay
