import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Tail
-- h'=Y/2−2h², p'=V−F', V'=−p−3hV. D=F'.
theorem modified (p V h F D : ℝ) :
    (2*p + 3*h*V - 3*p^2/2 - 3*F*p/2)*(V-D) +
    (2*V + 3*h*p)*(-p-3*h*V) +
    3*p*V*((p+F)/2-2*h^2) - 3*p^2*D/4 +
    3*h*(p^2+V^2+3*h*p*V-p^3/2-3*F*p^2/4)
    = -(2*p + 3*h*V - 3*p^2/4 - 3*F*p/2)*D -
      6*h^2*p*V - 3*h*p^3/2 - 9*h*F*p^2/4 := by ring

theorem crossTerm (p v : ℝ) :
    -(p^2+v^2) ≤ 2*p*v ∧ 2*p*v ≤ p^2+v^2 := by
  constructor <;> nlinarith [sq_nonneg (v+p), sq_nonneg (v-p)]

theorem fluid (c u : ℝ) (hc : 0 ≤ c) (he : c ≤ 1) (hu : u ≤ 0) :
    2*u ≤ (1-3*c)*u ∧ (1-3*c)*u ≤ -2*u := by
  constructor <;> nlinarith

theorem bootstrap (s q : ℝ) (hs : 0 < s) (hb : s ≤ 1/100000)
    (hq : q ≤ 9*s/1000) :
    q + 9*s^2/2 < s/100 := by nlinarith

theorem budget (w b : ℝ) (hw : w ≤ 4*b) (hb : 0 ≤ b) :
    11*w/10 + 7*b/150 ≤ 9*b/2 := by linarith

theorem conversion (a b r : ℝ) (h : a = b * r) :
    a^2 - b^2 = b^2 * (r-1) * (r+1) := by rw [h]; ring
#print axioms modified
#print axioms crossTerm
#print axioms fluid
#print axioms bootstrap
#print axioms budget
#print axioms conversion
end Tail
