import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Gate

theorem fourth (x e : ℝ) :
    (1+e*x)^4-1=4*e*(x+e*x^2*(3/2+e*x*(1+e*x/4))) := by ring

theorem cadence (p q r t c : ℝ) (a : p+r=2*c*q) (b : q+t=2*c*r) :
    (q-p)+(t-r)=2*c*(r-q) := by linarith

theorem unique (x y d r : ℝ) (hr : r ≠ 0)
    (hx : d=2*x*r) (hy : d=2*y*r) : x=y := by
  have H : (x-y)*r=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp H).resolve_right hr)

theorem parity (x y : ℝ) (he : x^2=y^2) (hp : 0 < x*y) : x=y := by
  have h : (x-y)*(x+y)=0 := by nlinarith
  rcases mul_eq_zero.mp h with a|a
  · exact sub_eq_zero.mp a
  · nlinarith [show x*(x+y)=0 by rw [a,mul_zero]]

theorem filter (x c : ℝ) :
    x-(1-c^2) = (x-2*(1-c))+(1-c)^2 := by ring

theorem getSquare (x c k : ℝ) (h : k*(x-2*(1-c))=x-(1-c^2)) :
    (k-1)*(x-2*(1-c))=(1-c)^2 := by linarith [filter x c]

theorem getFreq (x y c k : ℝ) (hp : k>1) (hx : 0 < x) (hy : 0 < y)
    (a : (k-1)*(x^2-2*(1-c))=(1-c)^2)
    (b : (k-1)*(y^2-2*(1-c))=(1-c)^2) : x=y := by
  have H : (k-1)*(x^2-y^2)=0 := by linarith
  have := (mul_eq_zero.mp H).resolve_left (ne_of_gt (sub_pos.mpr hp))
  nlinarith

theorem tangent (x y : ℝ) :
    x^4-3*x^2*y^2+2*x*y^3 = x*(x-y)^2*(x+2*y) := by ring

variable {ι : Type}
theorem posMoments (s : Finset ι) (w x : ι → ℝ) (y : ℝ)
    (hy : 0 < y) (hw : ∀ i ∈ s, 0 < w i) (hx : ∀ i ∈ s, 0 < x i)
    (h1 : ∑ i ∈ s, w i*x i = y)
    (h2 : ∑ i ∈ s, w i*(x i)^2 = y^2)
    (h4 : ∑ i ∈ s, w i*(x i)^4 = y^4) : ∀ i ∈ s, x i = y := by
  let F (i : ι) := (w i*x i)*(x i+2*y)*(x i-y)^2
  have H : ∑ i ∈ s, F i = 0 := by
    calc
      _ = ∑ i ∈ s, (w i*(x i)^4-(w i*(x i)^2)*(3*y^2)+(w i*x i)*(2*y^3)) := by
        apply Finset.sum_congr rfl
        intro i _
        dsimp [F]
        ring
      _ = 0 := by
        rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.sum_mul,← Finset.sum_mul,h1,h2,h4]
        ring
  have pp (i : ι) (hi : i ∈ s) : 0 < w i*x i*(x i+2*y) :=
    mul_pos (mul_pos (hw i hi) (hx i hi)) (by linarith [hx i hi])
  have nn : ∀ i ∈ s, 0 ≤ F i := fun i hi => mul_nonneg (pp i hi).le (sq_nonneg _)
  intro i hi
  have h0 := (Finset.sum_eq_zero_iff_of_nonneg nn).mp H i hi
  have : (x i-y)^2=0 := (mul_eq_zero.mp h0).resolve_left (ne_of_gt (pp i hi))
  nlinarith

theorem energy (w a S : ℝ) (hw : w ≠ 0) :
    a^2/w - 2*S*a + S^2*w = (a-S*w)^2/w := by
  field_simp
  ring

theorem drift (a b v r : ℝ) :
    (r*b)*a=(r*a)*b ∧ (v*b^4)*a^4=(v*a^4)*b^4 := by
  constructor <;> ring

#print axioms fourth
#print axioms cadence
#print axioms unique
#print axioms parity
#print axioms filter
#print axioms getSquare
#print axioms getFreq
#print axioms tangent
#print axioms posMoments
#print axioms energy
#print axioms drift
end Gate
