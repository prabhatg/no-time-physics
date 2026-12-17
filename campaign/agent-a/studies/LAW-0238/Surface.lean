import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Surface

theorem staticZero (f Δ : ℝ) (hΔ : 0 < Δ) :
 (1-3*f)*Δ=0 ↔ 3*f=1 := by
 rw [mul_eq_zero]
 constructor
 · intro H
   rcases H with h | h
   · linarith
   · linarith
 · intro h
   left
   linarith

theorem gradientLoss (f Δ : ℝ) (hΔ : 0 < Δ) (hf : 3*f<1) :
 0 < (1-3*f)*Δ := mul_pos (by linarith) hΔ

theorem inertia (f X : ℝ) (hf : 0<f) (hx : 0<X) : -3*f*X < 0 := by
 exact mul_neg_of_neg_of_pos (by linarith) hx

theorem trace (f X Y z : ℝ) :
 2*(-3*f*X+z)+2*(X-Y)+2*((1-3*f)*(Y-X)-z) = -6*f*Y := by ring

theorem anyTilt (f X Y z : ℝ) (kin : z<3*f*X)
 (ang : (1-3*f)*(Y-X)≤z) : Y-X<3*f*Y := by linarith

theorem complete (f X h P J L : ℝ)
 (eq : 3*f*(2*h*X-J)+2*(L^2-h*P)=0) :
 4*(1-3*f)*(L^2-3*f*J/2)+9*f^2*X^2 =
 (2*(1-3*f)*h-3*f*X)^2+4*(1-3*f)*h*(P-(1-3*f)*h) := by
 linear_combination (2*(1-3*f))*eq

theorem drift (f X h P J L : ℝ) (hf : 5/100≤f) (hf' : f≤7/100)
 (hX : 0≤X) (hX' : X≤11/10) (hJ : 79/100≤J) (hh : 0≤h)
 (ang : (1-3*f)*h≤P) (eq : 3*f*(2*h*X-J)+2*(L^2-h*P)=0) :
 4/100 < L^2 := by
 have he : (79/100)*h≤P := by nlinarith [mul_le_mul_of_nonneg_right hf' hh]
 have hj : 79/2000 ≤ f*J := by nlinarith [mul_le_mul_of_nonneg_left hJ (show 0 ≤ f by linarith)]
 have hx : f*X ≤ 77/1000 := by nlinarith [mul_le_mul_of_nonneg_right hf' hX]
 nlinarith [mul_le_mul_of_nonneg_right he hh,mul_le_mul_of_nonneg_right hx hh,
   sq_nonneg (1580*h-231)]

theorem residualMargin (f X h P J L : ℝ) (hf : 5/100≤f) (hf' : f≤7/100)
 (hX : 0≤X) (hX' : X≤11/10) (hJ : 79/100≤J) (hh : 0≤h)
 (ang : (1-3*f)*h≤P+1/100)
 (eq : -1/100 ≤ 3*f*(2*h*X-J)+2*(L^2-h*P)) :
 3/100 < L^2 := by
 have he : (79/100)*h≤P+1/100 := by nlinarith [mul_le_mul_of_nonneg_right hf' hh]
 have hj : 79/2000 ≤ f*J := by nlinarith [mul_le_mul_of_nonneg_left hJ (show 0 ≤ f by linarith)]
 have hx : f*X ≤ 77/1000 := by nlinarith [mul_le_mul_of_nonneg_right hf' hX]
 nlinarith [mul_le_mul_of_nonneg_right he hh,mul_le_mul_of_nonneg_right hx hh,
   sq_nonneg (1580*h-241)]

theorem duration (b₁ b₂ t R : ℝ) (lo : 9/10≤b₁) (hi : b₂≤11/10)
 (hr : 0≤R) (hb : t/5 < R*(b₂-b₁)) : t<R := by
 nlinarith [mul_le_mul_of_nonneg_left hi hr, mul_le_mul_of_nonneg_left lo hr]

theorem radialCost (w : ℝ) (hw : 198/1000000≤w) :
 10 < 260000000*w^2 := by nlinarith [sq_nonneg (w-198/1000000)]

theorem packetLow (l : ℝ) (hl : 200000≤l) :
 4*l^2 < 60*l^2-210*(l/2)^2-530*260000000 := by
 nlinarith [sq_nonneg (l-200000)]

theorem packetHigh (l : ℝ) (hl : 200000≤l) :
 110*(103/100)*l^2 - 140*(2*l)^2 < -400*l^2 := by
 nlinarith [sq_nonneg (l-200000)]

theorem upperExchange (e : ℝ) (lo : 0≤e) (hi : e≤31/1000) :
 -3/4 + 17/4*e + 3*e^2 < -3/5 := by
 nlinarith [mul_le_mul_of_nonneg_right hi lo]

theorem closure (K G z : ℝ) (hk : K=2+3*z^2)
 (hg : G= -2/15-z^2/5) : 0<K ∧ 15*G= -K := by
 constructor <;> nlinarith [sq_nonneg z]

#print axioms staticZero
#print axioms gradientLoss
#print axioms inertia
#print axioms trace
#print axioms anyTilt
#print axioms complete
#print axioms drift
#print axioms residualMargin
#print axioms duration
#print axioms radialCost
#print axioms packetLow
#print axioms packetHigh
#print axioms upperExchange
#print axioms closure
end Surface
