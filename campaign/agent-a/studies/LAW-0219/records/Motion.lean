import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
namespace Motion
theorem light (a u r : ℝ) (_ha : 0<a) (hu : 0<u) (hr : 0<r) :
    (2*u/r)/(2*u/a) = a/r := by
  field_simp
  ring

theorem read (a x r : ℝ) (hr : 0<r) :
    ((a+x)/r+(a-x)/r)/2 = a/r ∧ ((a+x)/r-(a-x)/r)/2=x/r := by
  constructor <;> field_simp <;> ring

theorem midpoint (a b v l r : ℝ) (hr : 0<r) (h : 0<a+b) :
    ((l+v*(a-(a+b)/2))/r+(l+v*(b-(a+b)/2))/r)/(a/r+b/r) = 2*l/(a+b) := by
  rw [← add_div]
  rw [← add_div]
  field_simp
  ring

theorem rate (a b v l r : ℝ) (hr : 0<r) (h : 0<a-b) :
    ((l+v*(a-(a+b)/2))/r-(l+v*(b-(a+b)/2))/r)/(a/r-b/r) = v := by
  rw [← sub_div,← sub_div]
  field_simp
  ring

theorem audit (p q r c a : ℝ) (hp : 0<p) (hq : 0<q) (hr : 0<r) (_ha : 0<a) :
    ((p*r*c^6)/p) / ((q*r*a^6)/q) = (c/a)^6 := by
  field_simp
  ring

#print axioms light
#print axioms read
#print axioms midpoint
#print axioms rate
#print axioms audit
end Motion
