import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace LocalTest
variable (t x a b c d h k r s : ℝ)
def defect (t x a b c : ℝ) := t*c-2*x*b-2*(t^2-x^2)*a
def fourth (t x a b : ℝ) := 3*(t^2-x^2)*a+6*x*b

theorem necessary : defect t x a (x*a+t*h) (2*t*a+2*x*h)=0 := by
  unfold defect
  ring

theorem fourth_rule :
    fourth t x a (x*a+t*h) = 3*(t^2+x^2)*a+6*t*x*h := by
  unfold fourth
  ring

theorem local_iff (ht : t ≠ 0) :
    (defect t x a b c = 0 ∧ d = fourth t x a b) ↔
    ∃ v : ℝ, b=x*a+t*v ∧ c=2*t*a+2*x*v ∧ d=3*(t^2+x^2)*a+6*t*x*v := by
  constructor
  · rintro ⟨hc,hd⟩
    unfold defect at hc
    refine ⟨(b-x*a)/t,?_,?_,?_⟩
    · field_simp
    · field_simp
      linear_combination hc
    · rw [hd]
      unfold fourth
      field_simp
      ring
  · rintro ⟨v,rfl,rfl,rfl⟩
    exact ⟨necessary t x a v,(fourth_rule t x a v).symm⟩

theorem singular_iff (hx : x ≠ 0) :
    (b=x*a ∧ d=3*x^2*a) ↔
    ∃ v : ℝ, b=x*a ∧ c=2*x*v ∧ d=3*x^2*a := by
  constructor
  · rintro ⟨hb,hd⟩
    exact ⟨c/(2*x),hb,(mul_div_cancel₀ c (mul_ne_zero (by norm_num) hx)).symm,hd⟩
  · rintro ⟨_,hb,_,hd⟩
    exact ⟨hb,hd⟩

theorem offsets :
    defect t x (a+h) (b+k) (c+r)=defect t x a b c+defect t x h k r := by
  unfold defect
  ring

theorem offsets_unique (h1 : defect 1 0 h k r=0)
    (h2 : defect (-1) 0 h k r=0) (h3 : defect 0 1 h k r=0) :
    h=0 ∧ k=0 ∧ r=0 := by
  unfold defect at *
  constructor
  · linarith
  constructor <;> linarith

theorem conformal_odd :
    x*(1-t^2-x^2)+t*(-2*t*x)=x*(1-x^2-3*t^2) := by ring
theorem conformal_even :
    2*t*(1-t^2-x^2)+2*x*(-2*t*x)=2*t*(1-t^2-3*x^2) := by ring
theorem conformal_cubic :
    fourth t x (1-t^2-x^2) (x*(1-x^2-3*t^2)) =
    3*((1-(t+x)^2)*(t+x)^2+(1-(t-x)^2)*(t-x)^2)/2 := by
  unfold fourth
  ring

theorem cubic_bias :
    fourth t x (a+h) (b+k) - fourth t x a b = fourth t x h k := by
  unfold fourth
  ring

theorem displacement_blind (h1 : h=0) :
    a+k*h=a := by rw [h1,mul_zero,add_zero]

theorem rank_formula (p f l m : ℝ) (hv : p+f+l+m+1=r) :
    (2*(p+l)+1-r=(p-f)+(l-m)) ∧ (2*(p+m)+1-r=(p-f)-(l-m)) := by
  constructor <;> linarith

theorem time_estimator :
    ((1+t+x)*(1+t-x)-(1-t-x)*(1-t+x))/4=t := by ring

theorem space_estimator :
    ((1+t+x)*(1-t+x)-(1-t-x)*(1+t-x))/4=x := by ring

theorem relative_lapse (ht : 0<t) (hb : 0<b)
    (h1 : t*a=r) (h2 : t*b=s) : r/s=a/b := by
  rw [← h1,← h2]
  field_simp
  ring
end LocalTest
#print axioms LocalTest.necessary
#print axioms LocalTest.fourth_rule
#print axioms LocalTest.local_iff
#print axioms LocalTest.singular_iff
#print axioms LocalTest.offsets
#print axioms LocalTest.offsets_unique
#print axioms LocalTest.conformal_odd
#print axioms LocalTest.conformal_even
#print axioms LocalTest.conformal_cubic
#print axioms LocalTest.cubic_bias
#print axioms LocalTest.displacement_blind
#print axioms LocalTest.rank_formula
#print axioms LocalTest.time_estimator
#print axioms LocalTest.space_estimator
#print axioms LocalTest.relative_lapse
