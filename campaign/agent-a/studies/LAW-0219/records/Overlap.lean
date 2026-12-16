import Mathlib.MeasureTheory.Measure.MeasureSpace
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Abel
namespace Overlap
open MeasureTheory

-- s is minus the launch offset from the initial archived event.
variable {E : Type*} [AddCommGroup E]
def hit (C : Set E) (X x : E) : Set E :=
  {s | s+x ∈ C ∧ X-(s+x) ∈ C}

-- Adding a future causal displacement preserves the open future cone.
theorem joint (C : Set E) (X n : E)
    (hc : ∀ s ∈ C, s+n ∈ C) :
    hit C X 0 ∩ hit C X n = hit C (X-n) 0 := by
  ext s
  simp only [Set.mem_inter_iff, hit, Set.mem_setOf_eq, add_zero]
  have e : X - (s+n) = X - n - s := by abel
  rw [e]
  constructor
  · exact fun h => ⟨h.1.1,h.2.2⟩
  · intro h
    have H := hc _ h.2
    rw [show X-n-s+n = X-s by abel] at H
    exact ⟨⟨h.1,H⟩,hc _ h.1,h.2⟩

theorem ratio [MeasurableSpace E] (C : Set E) (X n : E)
    (hc : ∀ s ∈ C, s+n ∈ C) (μ : Measure E)
    (k t x u : ℝ) (hk : 0 < k) (ht : |x| < t)
    (hs : (μ (hit C X 0)).toReal = k*(t^2-x^2)^2)
    (hj : (μ (hit C (X-n) 0)).toReal = k*((t-u)^2-(x-u)^2)^2) :
    (μ (hit C X 0 ∩ hit C X n)).toReal / (μ (hit C X 0)).toReal =
      (1 - 2*u/(t+x))^2 := by
  have hpos : 0 < t+x := by linarith [(abs_lt.mp ht).1]
  have hdiff : 0 < t-x := by linarith [(abs_lt.mp ht).2]
  rw [joint _ _ _ hc,hj,hs,show t^2-x^2=(t+x)*(t-x) by ring]
  field_simp
  ring

theorem extract (a u : ℝ) (ha : 0<a) (hu : 2*u<a) :
    1 - Real.sqrt ((1 - 2*u/a)^2) = 2*u/a := by
  rw [Real.sqrt_sq (by linarith [(div_lt_one ha).mpr hu] : 0 ≤ 1 - 2*u/a)]
  ring

theorem clock (a t x u : ℝ) (ha : 0<a) (ht : |x| < t) (hu : 0<u) :
    (2*u/a)^2/((2*u/(t+x))*(2*u/(t-x))) = (t^2-x^2)/a^2 := by
  have hpos : 0 < t+x := by linarith [(abs_lt.mp ht).1]
  have hdiff : 0 < t-x := by linarith [(abs_lt.mp ht).2]
  field_simp
  ring

theorem contrast (a b u : ℝ) (ha : 0<a) (hb : 0<b) (hu : 0<u) :
    (2*u/b-2*u/a)/(2*u/b+2*u/a) = (a-b)/(a+b) := by
  have hv : 0 < 2*u/b+2*u/a := by positivity
  rw [div_eq_div_iff hv.ne' (by positivity)]
  field_simp
  ring

theorem ruler (a b x u : ℝ) (ha : |x|<a) (hb : |x|<b) (hu : 0<u) :
    ((2*u/(b-x)-2*u/(a+x))/(2*u/(b-x)+2*u/(a+x))
    - (2*u/(b+x)-2*u/(a-x))/(2*u/(b+x)+2*u/(a-x))) / 2 = 2*x/(a+b) := by
  have ap : 0<a+x := by linarith [(abs_lt.mp ha).1]
  have am : 0<a-x := by linarith [(abs_lt.mp ha).2]
  have bp : 0<b+x := by linarith [(abs_lt.mp hb).1]
  have bm : 0<b-x := by linarith [(abs_lt.mp hb).2]
  rw [contrast _ _ _ ap bm hu,contrast _ _ _ am bp hu]
  rw [show a+x+(b-x)=a+b by ring,show a-x+(b+x)=a+b by ring]
  have h : 0<a+b := by linarith
  field_simp
  ring

theorem harmonic (a b x : ℝ) (ha : 0<a) (hb : 0<b) (hx : 0<x) :
    2 * (x/a) * (x/b) / (x/a + x/b) = 2*x/(a+b) := by
  have h : 0 < x/a + x/b := by positivity
  rw [div_eq_div_iff h.ne' (by positivity)]
  field_simp
  ring

theorem dilation (a x : ℝ) (ha : 0<a) :
    1 - (x/a)^2 = (a^2-x^2)/a^2 := by
  field_simp

#print axioms harmonic
#print axioms dilation
#print axioms joint
#print axioms ratio
#print axioms extract
#print axioms clock
#print axioms contrast
#print axioms ruler
end Overlap
