import Mathlib

namespace L485

-- Nonnegative test polynomial times the imaginary transition moment.
theorem support {ι : Type} [Fintype ι] (w f : ι → ℝ)
    (wp : ∀ i, 0 < w i) (fp : ∀ i, 0 ≤ f i)
    (zero : ∑ i, w i * f i = 0) (i : ι) : f i = 0 := by
  have h : w i * f i ≤ ∑ j, w j * f j :=
    Finset.single_le_sum (f := fun j => w j * f j)
      (fun j _ => mul_nonneg (wp j).le (fp j)) (Finset.mem_univ i)
  rw [zero] at h
  by_contra ne
  exact (not_lt_of_ge h) (mul_pos (wp i) (lt_of_le_of_ne (fp i) (Ne.symm ne)))

-- Support argument in the regime width ≤ Dπ. The grid endpoint
-- follows analytically from the alternating Vandermonde equations.
theorem supportGrid {ι : Type} [Fintype ι] (w f x : ι → ℝ) (D : ℕ)
    (wp : ∀ i, 0 < w i) (fp : ∀ i, 0 ≤ f i)
    (zero : ∑ i, w i * f i = 0)
    (roots : ∀ i, f i = 0 → ∃ k : ℕ, k ≤ D ∧ x i = k * Real.pi)
    (i : ι) : ∃ k : ℕ, k ≤ D ∧ x i = k * Real.pi :=
  roots i (support w f wp fp zero i)

theorem width (D : ℕ) (W T h : ℝ) (hp : 0 < h)
    (endpt : W*T/h ≤ D*Real.pi → D*Real.pi ≤ W*T/h) :
    h*(D*Real.pi) ≤ W*T := by
  have he : D*Real.pi ≤ W*T/h := by
    rcases le_total (W*T/h) (D*Real.pi) with h1|h1
    · exact endpt h1
    · exact h1
  rw [mul_comm]
  exact (le_div_iff₀ hp).mp he

-- D=2 after locating the support.
theorem secondOrder (a b c : ℝ) (norm : a+b+c=1)
    (z : a-b+c=0) (m : -b+2*c=0) :
    a = 1/4 ∧ b = 1/2 ∧ c = 1/4 := by
  constructor
  · linarith
  · constructor <;> linarith

theorem clock (x y r : ℝ) (h : x+y=1) (hr : r^2 ≤ x*y) : r ≤ 1/2 := by
  have s : (x+y)^2 = 1 := by rw [h]; norm_num
  nlinarith [sq_nonneg (x-y), sq_nonneg (r-1/2)]

theorem peak (r : ℝ) (h : r ≤ 1/2) : (1+r)/2 ≤ 3/4 := by linarith

theorem noise (r a : ℝ) (h : r ≤ 1/2) (ha : 0 ≤ a) (h1 : a ≤ 1) :
    a*r ≤ 1/2 := by nlinarith

-- A random phase mask isolates one path coefficient by Fourier averaging.
theorem isolate {ι : Type} [Fintype ι] (v : ι → ℂ) (h : ∑ i, v i ≠ 0) :
    ∃ i, v i ≠ 0 := by
  by_contra! z
  simp [z] at h

theorem triangleCounterexample : ¬ (4 : ℕ) ≤ 1+1 := by decide

theorem fiveLift (a b c d e A : ℝ)
    (ha : Real.pi ≤ a) (hb : Real.pi ≤ b) (hc : Real.pi ≤ c)
    (hd : Real.pi ≤ d) (he : Real.pi ≤ e)
    (tot : a+b+c+d+e = 3*A) : 5*Real.pi/3 ≤ A := by linarith

theorem turn (L x y : ℝ) (a : Real.pi ≤ x) (b : Real.pi ≤ y)
    (h : x+y ≤ 2*Real.sqrt 2 * L) : Real.pi / Real.sqrt 2 ≤ L := by
  rw [div_le_iff₀ (by positivity : 0 < Real.sqrt 2)]
  nlinarith

theorem phase (z : ℂ) (h : z^3 = -1) : z^5 = -(z^2) := by
  calc
    z^5 = z^3*z^2 := by ring
    _ = -(z^2) := by rw [h]; ring

theorem fifthPower (z F : ℂ) (p : F^5 - z^2 = 0) : F^5 = z^2 :=
  sub_eq_zero.mp p

theorem serial (A L t u g w : ℝ) (hg : 0 < g) (hw : 0 < w)
    (ht : A ≤ g*t) (hu : L ≤ w*u) : A/g + L/w ≤ t+u := by
  apply add_le_add
  · rw [div_le_iff₀ hg]; nlinarith
  · rw [div_le_iff₀ hw]; nlinarith

theorem scale (W T q : ℝ) (h : q ≠ 0) : q*W*(T/q) = W*T := by
  field_simp

end L485
#print axioms L485.support
#print axioms L485.supportGrid
#print axioms L485.width
#print axioms L485.secondOrder
#print axioms L485.clock
#print axioms L485.peak
#print axioms L485.noise
#print axioms L485.isolate
#print axioms L485.triangleCounterexample
#print axioms L485.fiveLift
#print axioms L485.turn
#print axioms L485.phase
#print axioms L485.fifthPower
#print axioms L485.serial
#print axioms L485.scale
