import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Primordial

theorem split (x y δ v : ℝ) (h : x^2+y^2+v=1) :
    (x+δ)^2+y^2-1 = 2*x*δ+δ^2-v := by linarith

theorem floor (x y v b B : ℝ) (h : x^2+y^2+v=1) (hb : b^2+y^2 ≤ B) :
    1-v-B ≤ x^2 := by nlinarith [sq_nonneg b]

theorem blind (x y B : ℝ) (h : x^2+y^2=1) (hB : y^2 ≤ B) (hx : x=0) :
    1 ≤ B := by rw [hx] at h; nlinarith

theorem wickPower (c A F L : ℝ) :
    4*c*A*(1-L*A)+F*A^2 = 4*c*A+(F-4*c*L)*A^2 := by ring

theorem orthogonal (x y a b z : ℝ) (h : x^2+y^2+z=1)
    (hba : b ≤ a) :
    b*(1-z) ≤ a*x^2+b*y^2 := by
  have := mul_nonneg (sub_nonneg.mpr hba) (sq_nonneg x)
  have hz : 1-z=x^2+y^2 := by linarith
  rw [hz]
  linarith

theorem bath (u : ℝ) (hu : u ≠ 0) :
    ((1+4*u^2)-1)^2/(4*u^2) = 4*u^2 := by
  field_simp
  ring

theorem Hcap (u e : ℝ) (h : e^2*(1+4*u^2)=u^2) :
    e^2 < 1/4 := by
  by_contra hneg
  have : 0 ≤ (e^2-1/4)*(1+4*u^2) := by
    exact mul_nonneg (sub_nonneg.mpr (le_of_not_gt hneg)) (by nlinarith [sq_nonneg u])
  linarith

theorem trap (u v : ℝ) (hu : u ≥ 1) (hv : v=4*u^2) : v ≥ 4 := by
  nlinarith

#print axioms split
#print axioms floor
#print axioms blind
#print axioms wickPower
#print axioms orthogonal
#print axioms bath
#print axioms Hcap
#print axioms trap
end Primordial

namespace Primordial
theorem radiation (Y V h dh : ℝ) (hh : dh = Y/2-2*h^2) :
    let dV := -Y-3*h*V
    let E := Y^2+V^2+3*h*Y*V-Y^3/2
    2*Y*V + 2*V*dV + 3*dh*Y*V + 3*h*V^2 + 3*h*Y*dV - 3*Y^2*V/2 + 3*h*E =
    -6*h^2*Y*V-3*h*Y^3/2 := by
  rw [hh]
  ring
theorem entry (u : ℝ) :
    (4*u^2)^2-(4*u^2)^3/2 = 16*u^4*(1-2*u^2) := by ring

#print axioms radiation
#print axioms entry
end Primordial
