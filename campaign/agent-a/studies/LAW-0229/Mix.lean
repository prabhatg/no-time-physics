import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.MeasureTheory.Integral.Bochner.Basic
open MeasureTheory
namespace Mix

theorem square (h b q g s w : ℝ) :
  q*h^2-2*q*g*h*(w*b)+(q+s+q*(g*w)^2)*b^2 =
  q*(h-g*w*b)^2+(q+s)*b^2 := by ring

theorem stable (h b q g s w : ℝ) (hq : 0<q) (hs : 0<s)
    (hn : b ≠ 0 ∨ h ≠ 0) :
    0 < q*(h-g*w*b)^2+(q+s)*b^2 := by
  by_cases hb : b = 0
  · have hh := hn.resolve_left (not_not.mpr hb)
    rw [hb]; simp only [mul_zero, sub_zero]; positivity
  · positivity

theorem bare (q s a : ℝ) (hs : 0<s) (ha : 1<a) (e : q=s/(a-1)) :
    0<q ∧ q*(q+s)-q^2*a=0 := by
  have hp : 0<a-1 := by linarith
  have h := (eq_div_iff hp.ne').mp e
  exact ⟨e.symm ▸ div_pos hs hp, by linear_combination -q*h⟩

-- Equations from varying the completed quadratic action with two sources.
theorem solve (h b q g s w f j : ℝ)
    (e : q*(h-g*w*b)=j)
    (a : (q+s)*b-g*w*q*(h-g*w*b)=q*w*f) :
    (q+s)*b=w*(q*f+g*j) ∧
    q*(q+s)*h=(q+s)*j+q*g*w^2*(q*f+g*j) := by
  constructor
  · linear_combination a + g*w*e
  · linear_combination q*g*w*a + (q+s+q*g^2*w^2)*e

-- Matrix element of q h = g O at any massive pole.
theorem residues (h t g s : ℝ) (e : -s*h=g*t) :
    s^2*h^2=g^2*t^2 ∧ s*(h*t)= -g*t^2 := by
  constructor
  · linear_combination (-s*h+g*t)*e
  · linear_combination -t*e

theorem aggregate {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω)
    (h t : Ω → ℝ) (s g : ℝ) (e : ∀ x, -s*h x=g*t x) :
    s*(∫ x, h x*t x ∂μ) = -g*(∫ x, (t x)^2 ∂μ) := by
  rw [← integral_const_mul, ← integral_const_mul]
  exact integral_congr_ae (Filter.Eventually.of_forall fun x => (residues _ _ _ _ (e x)).2)

theorem rank (m d a g s : ℝ) (hs : 0<s) (e : s*m= -g*a)
    (f : s^2*d=g^2*a) : m^2=d*a := by
  apply mul_left_cancel₀ (show s^2 ≠ 0 by positivity)
  linear_combination (s*m-g*a)*e - a*f

theorem matchPole (a s w : ℝ) (hw : 0<w) (h : a*w=s*w) :
    a=s := mul_right_cancel₀ hw.ne' h

theorem ratio (a x y e : ℝ) (h : (1-e)*y ≤ a)
    (k : a ≤ (1+e)*x) : y-x ≤ e*(x+y) := by linarith

theorem rotation (x y u v : ℝ) :
    (x^2+y^2)*(u^2+v^2)-(x*u+y*v)^2=(x*v-y*u)^2 := by ring

theorem phase (a s w q : ℝ) :
    (q^2*w/(s+q))*(a^2*w/(s+q))=(q*a*w/(s+q))^2 := by ring

theorem decay (k g s z : ℝ) (h : 0<s) :
   -((k^2+s)*(-g*z/s))+k^2*(-g*z/s) = g*z := by field_simp; ring

theorem boundary (w dw ddw f df ddf k : ℝ) :
   w*(ddf+k^2*f)-(ddw+k^2*w)*f =
   (dw*df+w*ddf)-(ddw*f+dw*df) := by ring

theorem filter (q a w s : ℝ) (hs : 0<s) (hq : 0<q) :
    (1/q+a*w/(s+q))*q^2-q=a*(q^2*w/(s+q)) := by field_simp; ring

theorem slopeBound (s b w k : ℝ) (hs : 0<s) (hb : 0<b)
    (hw : 0≤w) (h : b^2*s*k≤2) : w*k≤2*(w/s)/b^2 := by
  rw [show 2*(w/s)/b^2=2*w/(s*b^2) by field_simp, le_div_iff₀ (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left h hw]

#print axioms square
#print axioms stable
#print axioms bare
#print axioms solve
#print axioms residues
#print axioms aggregate
#print axioms rank
#print axioms matchPole
#print axioms ratio
#print axioms rotation
#print axioms phase
#print axioms decay
#print axioms boundary
#print axioms filter
#print axioms slopeBound
end Mix
