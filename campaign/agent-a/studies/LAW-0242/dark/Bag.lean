import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bag

theorem equilibrium (f y h v a : ℝ) (hv : v=0) (ha : a=0)
    (hd : a=f-y-3*h*v) : f=y := by
  rw [hv] at hd
  linarith

theorem matching (r p f rad bag : ℝ)
    (ht : f=r-3*p) (h : r=rad+bag) (hp : 3*p=rad-3*bag) :
    4*bag=f ∧ 4*rad=3*(r+p) := by constructor <;> linarith

theorem radiation (r h rd b : ℝ) (hd : rd= -h*(4*r-4*b)) :
    rd+4*h*(r-b)=0 := by linarith

theorem thermal (r f g s : ℝ) (hp : 4*r-f ≠ 0)
    (hs : s*(4*r-f)=r-g) :
    s=(4*r-g)/(4*r-f)-3*r/(4*r-f) := by
  rw [← sub_div]
  apply (eq_div_iff hp).mpr
  linarith

theorem sameTemperature (dt de gap drift integral : ℝ)
    (h1 : dt=gap-3*drift)
    (h2 : de=gap-3*(drift+integral))
    (h0 : integral=0) : dt=de := by linarith

theorem sound (a j p : ℝ)
    (hl : 249/1000 ≤ a) (hu : a ≤ 251/1000)
    (h1 : -2/1000 ≤ j) (h2 : j ≤ 2/1000)
    (h : 3*p*a^2=a-j-3*a^2) :
    3/10 < p ∧ p < 37/100 := by
  have hs : 0 ≤ a^2 := sq_nonneg _
  have hu2 : a^2 ≤ (251/1000)^2 := by nlinarith
  have hl2 : (249/1000)^2 ≤ a^2 := by nlinarith
  constructor
  · by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_right hn hs]
  · by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_right hn hs]

#print axioms equilibrium
#print axioms matching
#print axioms radiation
#print axioms thermal
#print axioms sameTemperature
#print axioms sound
end Bag
