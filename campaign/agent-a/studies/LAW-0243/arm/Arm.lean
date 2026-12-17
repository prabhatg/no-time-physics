import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas

namespace AtomArm
-- The slow coefficient is chosen positive by orientation.
theorem bounds (s t : ℝ) (hs : s^2 = 1) (ht : t^2 = 1) :
    0 < 60-28*s+15*t ∧ 0 < 100-25*t ∧ 0 < 80+21*s+20*t := by
  have sb : -1 ≤ s ∧ s ≤ 1 := by constructor <;> nlinarith
  have tb : -1 ≤ t ∧ t ≤ 1 := by constructor <;> nlinarith
  exact ⟨by linarith,by linarith,by linarith⟩

theorem strain (a b c : ℝ) :
    12*((3*a-28*b+3*c)^2+(5*a-5*c)^2+(4*a+21*b+4*c)^2)
      = 600*a^2+14700*b^2+600*c^2 := by ring

theorem massMoment (a b c : ℝ) :
    3*(-6*a+16*b-c)^2+4*(-3*a-12*b+2*c)^2+
      3*(2*a-12*b-3*c)^2+4*(6*a+9*b+c)^2 =
      300*a^2+2100*b^2+50*c^2 := by ring

theorem orientation (a b c : ℝ) (ha : a^2 = 1)
    (h₁ : 0 < 3*a-28*b+3*c) (h₂ : 0 < 5*a-5*c)
    (h₃ : 0 < 4*a+21*b+4*c) : a = 1 := by
  have hp : 0 < a := by linarith
  nlinarith

theorem equalSpan (t : ℝ) :
    (3-28*(t/14)+3*(t/4)) + (5-5*(t/4)) +
      (4+21*(t/14)+4*(t/4)) = 12 := by ring

-- Absolute residues at a single off-pole frequency, in the chosen units.
theorem lift (b c d e : ℝ)
   (hL : 12-7*b+2*c = 12-7*d+2*e)
   (hR : -3-7*b+c/3 = -3-7*d+e/3) : b=d ∧ c=e := by
   constructor <;> linarith

theorem clock (f : ℝ → ℝ) (a b : ℝ) (ab : a ≤ b)
    (hc : ContinuousOn f (Set.Icc a b)) (ha : f a < 0) (hb : 0 < f b) :
    ∃ t ∈ Set.Icc a b, f t = 0 :=
  intermediate_value_Icc ab hc ⟨ha.le,hb.le⟩

theorem contrast (x y r : ℝ) (hx : 0 < x) (h : 0 ≤ r)
    (hxy : x*(1+r) < y*(1-r)) : x < y ∨ 1 < r := by
   by_cases t : 1 < r
   · exact Or.inr t
   · left
     by_contra! hh
     nlinarith [mul_nonneg hx.le h, mul_le_mul_of_nonneg_right hh (sub_nonneg.mpr (le_of_not_gt t))]

#print axioms bounds
#print axioms strain
#print axioms massMoment
#print axioms orientation
#print axioms equalSpan
#print axioms lift
#print axioms clock
#print axioms contrast
end AtomArm
