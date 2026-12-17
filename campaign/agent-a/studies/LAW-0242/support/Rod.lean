import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Rod

-- C = c², B = ratio of lumped tip to distributed inertia.
theorem passive (C B R : ℝ) (hc : 0 < C) (hu : C ≤ 1) (hb : 0 ≤ B)
    (eq : 16*C*R = -5*(C+2+6*B)) : R ≤ -15/16 := by
  by_contra! h
  nlinarith [mul_pos hc (show 0 < R+15/16 by linarith)]

theorem eliminate (C B R S Y : ℝ) (hc : C ≠ 0) (hb : B ≠ 0)
    (hR : 16*C*R = -5*(C+2)) (hS : 16*C*S = -5*(C+2+6*B))
    (hy : 3*B*(Y-R)=R-S) : 16*Y = -5 := by
  have h0 : C*B*(16*Y+5)=0 := by
    linarith [congrArg (B * ·) hR, congrArg (C * ·) hy]
  have hh := (mul_eq_zero.mp h0).resolve_left (mul_ne_zero hc hb)
  linarith

theorem mismatch (C R S d : ℝ) (hR : 16*C*R = -5*(C+2))
    (hS : 16*C*S = -5*(C+4+2*d)) :
    16*C*(2*R-S)+5*C = 10*d := by linarith

theorem precision (C d : ℝ)
    (h : 2*|d| < C/100) : -C < 200*d ∧ 200*d < C := by
  constructor <;> linarith [le_abs_self d, neg_le_abs d]

theorem compliance (A B U V t : ℝ) (ha : U*A = 1)
    (hb : V*B = 1) (eq : V = U-t) : B-A=t*A*B := by
  rw [eq] at hb
  linarith [congrArg (B * ·) ha, congrArg (A * ·) hb]

#print axioms passive
#print axioms eliminate
#print axioms mismatch
#print axioms precision
#print axioms compliance
end Rod

namespace Diamond
-- R and U stand for τ² times the local Ricci scalar and timelike component.
theorem densityTerm (R U G n : ℝ) (h : 180*n=6*U-R) (hg : 2*G=2*U+R) :
    90*n=3*G-2*R := by linarith

theorem chainPrediction (R U n y d2 d3 : ℝ) (h : 180*n=6*U-R)
    (hy : 72*y= -U) (h2 : 315*d2=2*R-6*U) (h3 : 315*d3=4*R-14*U) :
    8*n=35*d2-21*d3 ∧ 16*y= -70*d2+35*d3 := by
  constructor <;> linarith

theorem vacuumAndDust (R U n y : ℝ) (h : 180*n=6*U-R) (hy : 72*y= -U) :
    (2*U+R=0 → 16*y= -5*n) ∧ (2*U=R → 8*y= -5*n) := by
  constructor <;> intro <;> linarith

theorem screened (R G n d p : ℝ) (h : 90*n=3*G-2*R)
    (hg : 3*G=2*d+3*p+R) (lo : 0 ≤ R) (hi : R ≤ d) :
    d+3*p ≤ 90*n ∧ 90*n ≤ 2*d+3*p := by
  constructor <;> linarith

#print axioms densityTerm
#print axioms chainPrediction
#print axioms vacuumAndDust
#print axioms screened
end Diamond
