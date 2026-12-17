import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Exit

-- U = a (1-q²)², K = 2 l²/3, l=q'. g is the local rate.
theorem balance (a q l g b h F : ℝ) :
    -4*a*q*(1-q^2)*l + 4*l*(3*a*q*(1-q^2)-(3*h+g)*l)/3
     + (4*g*l^2/3-h*(4*b-F))
     = -h*(4*l^2 + 4*b-F) := by ring

theorem trace (U K b F : ℝ) :
    4*(U+K+b) - 3*(2*K+(4*b-F)/3) = 4*U-2*K+F := by ring

theorem entropy (T S b F h g l Sd : ℝ)
    (he : 3*T*S = 4*b-F) (hf : T*Sd = 4*g*l^2/3-h*(4*b-F)) :
    T*(Sd+3*h*S) = 4*g*l^2/3 := by
  linear_combination hf + h*he

theorem arrow (g l : ℝ) (hg : 0 ≤ g) : 0 ≤ 4*g*l^2/3 := by
  have := mul_nonneg hg (sq_nonneg l)
  linarith

-- Derivative of Friedmann constraint when h'=Y/2-2h²
theorem constraint (h Y V r F : ℝ) (he : (1+Y)*h^2+h*V=r+Y^2/4) :
    V*h^2+2*(1+Y)*h*(Y/2-2*h^2)+(Y/2-2*h^2)*V+
    h*(F-Y-3*h*V)+h*(4*r-F)-Y*V/2 = 0 := by
  linear_combination -4*h*he

theorem exit_section (Y h : ℝ) : Y/2-2*h^2+h^2 ≤ 0 ↔ Y ≤ 2*h^2 := by
  constructor <;> intro a <;> linarith

theorem contamination (D b : ℝ) (hb : 0 < b) (hd : 18*b ≤ 100*D) :
    b < 100*D := by linarith

-- Later, allow an oscillating scalar as large as the square root of the fluid density.
theorem coefficients (h L F u : ℝ) (hu : 0 ≤ u) (hh : h ≤ 61*u/10)
    (hl : L ≤ 203*u/100) (hf : F ≤ u/10000) :
    3*(h+L+F) ≤ 25*u := by linarith

theorem budget (S W D : ℝ) (hw : W ≤ 4*S^2) (hd : D ≤ 100*S^2/3) :
    11*W/10+D ≤ 40*S^2 := by nlinarith [sq_nonneg S]

theorem continuation (S Q d : ℝ) (hp : 0 < S) (hs : S ≤ 1/100000)
    (hq : Q ≤ S) (hd : d ≤ 40*S^2) : Q+d < 2*S := by nlinarith

theorem missed (c a : ℝ) (hc : 6000000 ≤ c) (ha : 999/1000 ≤ a) :
    5900000 < c*a^2 := by
  have h : (999/1000:ℝ)^2 ≤ a^2 := by nlinarith
  nlinarith only [h,mul_le_mul_of_nonneg_right hc (sq_nonneg a)]

theorem cp_null (B r : ℝ) (hz : B = 0) : B - r*B = 0 := by rw [hz];ring

#print axioms balance
#print axioms trace
#print axioms entropy
#print axioms arrow
#print axioms constraint
#print axioms exit_section
#print axioms contamination
#print axioms coefficients
#print axioms budget
#print axioms continuation
#print axioms missed
#print axioms cp_null
end Exit
