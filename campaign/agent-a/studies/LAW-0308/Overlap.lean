import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Overlap
variable {𝕜 : Type} [Field 𝕜] [CharZero 𝕜]
open Finset
-- The real and imaginary components of the contracted vector are x,y.
theorem positive {H V : Type} [Fintype H] [Fintype V] (x y : H → V → ℝ) :
    0 ≤ ∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k) := by
  have h : (∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k)) =
      ∑ k, ((∑ i, x i k)^2+(∑ j, y j k)^2) := by
    simp only [pow_two, sum_add_distrib, sum_mul, mul_sum]
    congr 1
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, x i k * x j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, y i k * y j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
  rw [h]
  exact sum_nonneg (fun _ _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
-- A,B are the contractions of growth columns with successor features.
-- For complex data choose B conjugated and G the corresponding Gram.
omit [CharZero 𝕜] in
theorem descent {P Q : Type} [Fintype P] [Fintype Q]
    (A B : P → Q → 𝕜) (G : P → P → 𝕜) (x y : P → 𝕜)
    (iso : ∀ p r, ∑ q, A p q * B r q = G p r) :
    ∑ q, (∑ p, x p * A p q)*(∑ r, y r * B r q) = ∑ p, ∑ r, (x p*y r)*G p r := by
  have aux (p r : P) :
      ∑ q, x p * A p q * (y r * B r q) = (x p*y r)*G p r := by
    rw [← iso, mul_sum]
    exact sum_congr rfl (fun _ _ => by ring)
  simp only [sum_mul, mul_sum]
  conv_rhs => rw [sum_comm]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [sum_comm]
  exact sum_congr rfl (fun j _ => aux j i)

-- For a real Gram at p=(1+i)/2, first column norm, imaginary cross,
-- then chain norm and real cross force the parent records to coincide.
theorem collapse (bv ek fk ac : ℝ)
    (a : 1+(2-2*bv)/4=1)
    (crossI : (ek-1)/2=0)
    (c : (2+2*fk)/4+(2-2*ek)/4=1)
    (crossR : ac=(1+fk)/2) : bv=1 ∧ ek=1 ∧ fk=1 ∧ ac=1 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem rectangle (a b c d u v w z : ℝ) (ha : a ≠ 0)
    (det : a*d=b*c) (e : a=u*w) (f : b=u*z) (g : c=v*w) : d=v*z := by
  apply mul_left_cancel₀ ha
  rw [det, e, f, g]
  ring

theorem reflect (x y xy : ℝ) :
    xy-2*x*y-2*y*x+4*x*y=xy := by ring
theorem binary (a z : ℝ) : a*(z-a)=0 ↔ a=0 ∨ a=z := by
  rw [mul_eq_zero, sub_eq_zero, eq_comm (a:=z)]
theorem fair (x y : ℝ) (h : x^2+y^2=x) : (2*x-1)^2+(2*y)^2=1 := by
  linear_combination 4*h
theorem noisy (w u r : ℝ) (hu : 0<u) (hr : 0<r) (hw : 0≤w)
    (h : u/(u+w) ≤ r) : u/r ≤ u+w := by
  rw [div_le_iff₀ (by linarith : 0 < u+w)] at h
  rw [div_le_iff₀ hr, mul_comm]
  exact h
theorem resolvable (n : ℝ) (h : 0<n) :
    1-(n/(n+1))^2=(2*n+1)/(n+1)^2 := by
  have hn : n+1≠0 := by linarith
  field_simp
  ring
theorem variance (a b : ℝ) (h : a=1) (j : b=1) : b-2*a+1=0 := by linarith
theorem recordLoss (x y u v : ℝ) (r : ℝ → ℝ) (h : x=y) (d : u≠v) :
    ¬ (r x=u ∧ r y=v) := by
  rintro ⟨a,b⟩
  apply d
  rw [← a, ← b, h]
theorem positivePair (x y : ℝ) (a : 0<x) (b : 0<y) : 0<x*y := mul_pos a b
theorem energy (x y z : ℝ) (h : x+y=z) (g : ℝ) : g*x+g*y=g*z := by
  rw [← mul_add, h]
theorem spectral (m z t : ℝ) (h : m < 2*t*z*(z+m)) :
    m-2*t*z*(z+m)<0 := sub_neg.mpr h
#print axioms positive
#print axioms descent
#print axioms collapse
#print axioms rectangle
#print axioms reflect
#print axioms binary
#print axioms fair
#print axioms noisy
#print axioms resolvable
#print axioms variance
#print axioms recordLoss
#print axioms positivePair
#print axioms energy
#print axioms spectral
end Overlap
namespace Overlap
theorem sharp (x y c : ℝ) (hc : c ≠ 0) (h : x*c=y*c) : x=y := mul_right_cancel₀ hc h
theorem noCopy (s c : ℝ) (hc : c ≠ 0) (h : c=c*s) : s=1 := by
  apply mul_left_cancel₀ hc
  rw [← h, mul_one]
theorem invisible (u v w : ℝ) (h : u+v=1) : u*w+v*w=w := by
  rw [← add_mul,h,one_mul]
#print axioms sharp
#print axioms noCopy
#print axioms invisible
end Overlap
