import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Opacity
theorem threshold (s m b : ℝ) (h : (1-b^2)*s=4*m^2) :
    (1-b^2)*s*(3-b^4)=4*m^2*(3-b^4) := by rw [h]

theorem derivative (b l : ℝ) :
    -4*b^3*l*(1-b^2)+(3-b^4)*2-(4-6*b^2)*(1-b^2)=
      2+10*b^2-8*b^4-4*b^3*l*(1-b^2) := by ring

theorem rootCap (u b : ℝ) (h : u^2=1-b^2) : u ≤ 1-b^2/2 := by
    nlinarith [sq_nonneg (u-1)]

theorem logCap (u b l : ℝ) (h : u^2=1-b^2) (hu : 0≤u)
    (hb : 0≤b) (hl : l*u ≤ 2*b) : l*(1-b^2) ≤ 2*b*(1-b^2/2) := by
  have t := mul_le_mul_of_nonneg_right hl hu
  have j := mul_le_mul_of_nonneg_left (rootCap u b h) (by show 0 ≤ 2*b; positivity)
  rw [← h]
  nlinarith

theorem remainder (b : ℝ) :
    2+10*b^2-8*b^4-4*b^3*(2*b*(1-b^2/2)) =
    2*(1-b^2)*(1+b^2*(6-2*b^2)) := by ring

theorem increasing (u b l : ℝ) (h : u^2=1-b^2) (hu : 0≤u)
    (hb : 0≤b) (hm : b^2<1) (hl : l*u ≤ 2*b) :
    0 < 2+10*b^2-8*b^4-4*b^3*l*(1-b^2) := by
  have k := mul_le_mul_of_nonneg_left (logCap u b l h hu hb hl) (by show 0 ≤ 4*b^3; positivity)
  have h₁ : 0<1-b^2 := by linarith
  have h₂ : 0<6-2*b^2 := by linarith
  have p : 0 < 2*(1-b^2)*(1+b^2*(6-2*b^2)) := by positivity
  linarith [remainder b]

theorem matchedStress (n E r : ℝ) :
    n/2*(r*E)+n/2*((2-r)*E)=n*E := by ring

theorem matchedPressure (n E r : ℝ) :
    n/2*(r*E/3)+n/2*((2-r)*E/3)=n*E/3 := by ring

theorem spectralSpread (n E r : ℝ) :
    n/2*(r*E-E)^2+n/2*((2-r)*E-E)^2=n*E^2*(1-r)^2 := by ring

theorem invariant (ph em ep rate : ℝ) :
    (ph-2*rate)+(em+rate)+(ep+rate)=ph+em+ep := by ring

theorem conservedCharge (em ep rate : ℝ) :
    (ep+rate)-(em+rate)=ep-em := by ring

theorem excess (n eq removed : ℝ) (h : 100*n≥269*eq)
    (p : 0<eq) (d : n-removed=eq) : 100*removed>62*n := by linarith

theorem blocked (m w s : ℝ) (h : 0≤m) (b : m≤2*w)
    (k : s^2=m^2-4*w^2) : s=0 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr b) (show 0 ≤ 2*w+m by linarith)]
#print axioms threshold
#print axioms derivative
#print axioms rootCap
#print axioms logCap
#print axioms remainder
#print axioms increasing
#print axioms matchedStress
#print axioms matchedPressure
#print axioms spectralSpread
#print axioms invariant
#print axioms conservedCharge
#print axioms excess
#print axioms blocked

theorem tangent (T M : ℝ) :
    T^4+3*M^4-4*M^3*T=(T-M)^2*((T+M)^2+2*M^2) := by ring

theorem concave (t m : ℝ) : 4*m^3*t ≤ t^4+3*m^4 := by
  have p : 0 ≤ (t-m)^2*((t+m)^2+2*m^2) := by positivity
  linarith [tangent t m]

theorem column (m u : ℝ) (h : 0<m) (k : 4*m^3*u ≤ m^4+3*m^4) :
    u ≤ m := by
  by_contra! h'
  have q : 0 < m^3*(u-m) := by
    have a : 0 < u-m := by linarith
    positivity
  linarith

#print axioms tangent
#print axioms concave
#print axioms column
end Opacity
