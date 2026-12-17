import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Crystal
variable {ι : Type}
-- Integrating out a positive optical block in modal coordinates.
theorem relaxMode (w u t f : ℝ) :
    w*(u+t*f)^2 = w*u^2+2*w*t*u*f+w*t^2*f^2 := by ring

theorem budget (s : Finset ι) (w t : ι → ℝ) (B R : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (h : B = R + ∑ i ∈ s, w i * (t i)^2) (hr : 0 ≤ R) :
    0 ≤ B-R ∧ B-R ≤ B := by
  have hn : 0 ≤ ∑ i ∈ s, w i * (t i)^2 :=
    Finset.sum_nonneg (fun i hi => mul_nonneg (hw i hi) (sq_nonneg _))
  constructor <;> linarith

theorem chain (k m d a : ℝ) :
    (k+m)*(k*d^2+m*(a-d)^2) - (k*d-m*(a-d))^2 = k*m*a^2 := by ring

theorem reindex (k m d a : ℝ) :
    (k*d-m*(a-d))^2 = (m*(a-d)-k*(a-(a-d)))^2 := by ring

theorem failLever : ((1:ℝ)/5-9*(4/5))^2 > 10^2*(1/5)^2 := by norm_num

theorem noCoupling (a b : ℝ) (h : b = -b) (hc : a=b) : a = 0 := by linarith

-- Upper tail using the norm of the actual drive
theorem surface (s : Finset ι) (f w : ι → ℝ) (c : ℝ)
    (hw : ∀ i ∈ s, c ≤ w i) :
    c * ∑ i ∈ s, f i ^ 2 ≤ ∑ i ∈ s, w i * f i ^ 2 := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (sq_nonneg _))

theorem band (s : Finset ι) (f w : ι → ℝ) (d a : ℝ)
    (hw : ∀ i ∈ s, d^2 ≤ (w i-a)^2) :
    d^2 * ∑ i ∈ s, f i ^ 2 ≤ ∑ i ∈ s, ((w i-a)*f i)^2 := by
  simp only [mul_pow]
  exact surface s f (fun i => (w i-a)^2) (d^2) hw

theorem octahedral (x y z : ℝ) (h : x+y+z = 1) :
    4*(x*y+y*z+z*x) ≤ 4/3 := by
  nlinarith [sq_nonneg (x-y), sq_nonneg (y-z), sq_nonneg (z-x),
    congrArg (fun t : ℝ => t^2) h]

theorem axis (x y z : ℝ) (h : x+y+z = 1) :
    4*(x*y+y*z+z*x) = 2*(1-(x^2+y^2+z^2)) := by
  nlinarith [congrArg (fun t : ℝ => t^2) h]

theorem refit (v : ℝ) : (1-v+3*v^2/10) ≥ 1/6 := by nlinarith [sq_nonneg (3*v-5)]

theorem hydro (x y p q : ℝ) :
    (x+q)*p+(y-p)*q = x*p+y*q := by ring

theorem joint (a b x y : ℝ) :
    (a+b)*(a*x^2+b*y^2) - (a*x+b*y)^2 = a*b*(x-y)^2 := by ring

-- Under a constant, healthy negative coefficient of sigma^2,
-- the explicit test gives an upper finite crossing of the scalar model.
theorem crossing (d a t : ℝ) (hd : 0 < d) (_ht : 0 ≤ t)
    (h : 0 < a-d*t) : t < a/d := by
  rw [lt_div_iff₀ hd]
  nlinarith

#print axioms relaxMode
#print axioms budget
#print axioms chain
#print axioms reindex
#print axioms failLever
#print axioms noCoupling
#print axioms surface
#print axioms band
#print axioms octahedral
#print axioms axis
#print axioms refit
#print axioms hydro
#print axioms joint
#print axioms crossing
end Crystal
