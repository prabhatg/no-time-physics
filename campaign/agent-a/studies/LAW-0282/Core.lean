import Mathlib.Topology.Order.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace Frame

theorem fast (a b c s : ℝ) (hb : 0 < b) (hs : 0 < s)
    (ha : s < a) (hc : 8*c < a*b) (h : s^3-a*s^2-b*s+c=0) :
    8*s < a := by
  have hpos := mul_pos (sub_pos.mpr ha) (pow_pos hs 2)
  apply lt_of_mul_lt_mul_right _ hb.le
  nlinarith only [hc,h,hpos]

theorem alternating (a r s n : ℝ) (ha : a < r) (hs : 8*s < a)
    (ht : r+s-n=a) : s < n ∧ 7*a < 8*(r-n) := by
  constructor <;> linarith

theorem perronScale (a b r s n : ℝ) (hs : 0 ≤ s) (hn : s ≤ n)
    (hd : n ≤ r) (ht : r+s-n=a) (hz : n*r+n*s-r*s=b) :
    r*(r-2*a) ≤ b ∧ b ≤ r*r := by
  have hr := le_trans (le_trans hs hn) hd
  constructor
  · nlinarith [mul_nonneg hr (show 0 ≤ a by linarith), mul_nonneg hs (hs.trans hn)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hd) (add_nonneg hr hs)]

-- The spin-2 helicity difference of four cannot occur in rank two.
theorem rotation (m : ℤ) (lo : -2 ≤ m) (hi : m ≤ 2) : m ≠ 2 - (-2) := by omega

theorem forward (E a : ℝ) (he : 0 < E) (h : a=2*E^2) : a ≠ 0 := by
  linarith [pow_pos he 2]

theorem projected (a e t : ℝ) (ht : 0 < t) (h : e ≠ 0) :
    -(a+2*e)/t^2 ≠ -(a-2*e)/t^2 := by
  intro eq
  field_simp at eq
  exact h (by linarith)

theorem mask (a b c d e : ℝ) (h : c=4*a)
    (ward : b= -a ∧ c= -2*a ∧ d=2*a ∧ e=0) :
    a=0 ∧ b=0 ∧ c=0 ∧ d=0 ∧ e=0 := by
  obtain ⟨h1,h2,h3,h4⟩ := ward
  exact ⟨by linarith, by linarith, by linarith, by linarith, h4⟩

-- Right derivative given in epsilon-delta form, no assumed uphill secant.
theorem rightStep (P : ℝ → ℝ) (x b d : ℝ) (hb : x < b) (hd : 0 ≤ d)
    (der : ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ h : ℝ, 0<h → h<δ →
      |(P (x+h)-P x)/h-d| < ε)
    (c : ℝ) (hc : 0 < c) :
    ∃ y ∈ Set.Ioc x b, P x+c*x < P y+c*y := by
  obtain ⟨δ,hδ,h⟩ := der c hc
  let t := min (b-x) δ / 2
  have hp : 0 < t := half_pos (lt_min (sub_pos.mpr hb) hδ)
  have ht : t < δ := by
    have h0 : 2*t ≤ δ := by unfold t; linarith [min_le_right (b-x) δ]
    linarith
  have hx : x+t ≤ b := by
    have h0 : 2*t ≤ b-x := by unfold t; linarith [min_le_left (b-x) δ]
    linarith
  refine ⟨x+t,⟨by linarith,hx⟩,?_⟩
  have hl := (abs_lt.mp (h t hp ht)).1
  have hs : -c < (P (x+t)-P x)/t := by linarith
  linarith [(lt_div_iff₀ hp).mp hs]

theorem ir (x p a v : ℝ) (small : x*v < 10*a)
    (tay : |p-a/6| ≤ x*v/60) : 0 < p := by
  linarith [(abs_le.mp tay).1]

theorem uv (u p v ε : ℝ) (hu : 0<u) (small : v < ε*u)
    (bd : |p| *u ≤ v) : p < ε := by
  apply lt_of_mul_lt_mul_right _ hu.le
  linarith [mul_le_mul_of_nonneg_right (le_abs_self p) hu.le]

#print axioms fast
#print axioms alternating
#print axioms perronScale
#print axioms rotation
#print axioms forward
#print axioms projected
#print axioms mask
#print axioms rightStep
#print axioms ir
#print axioms uv
end Frame

namespace Frame
theorem flatPlanes (x y : ℝ) (hx : x ≤ 1) (hy : y ≤ 1) :
    160*(2-x-y)+128*(x-y)^2 = 0 ↔ x=1 ∧ y=1 := by
  constructor
  · intro e
    constructor <;> nlinarith [sq_nonneg (x-y)]
  · rintro ⟨rfl,rfl⟩
    norm_num

theorem criticalSplit (x : ℝ) (hx : x < 1) :
    1-(1/640:ℝ)*640 = 0 ∧ 0 < 1-(1/640:ℝ)*320*(1+x) := by
  constructor <;> linarith

theorem gasFlux (w c : ℝ) (hw : 0 < w) (hc : c < 1) :
    0 < 144*w^3*(1-c) := by
  exact mul_pos (mul_pos (by norm_num) (pow_pos hw 3)) (sub_pos.mpr hc)

#print axioms flatPlanes
#print axioms criticalSplit
#print axioms gasFlux
end Frame
