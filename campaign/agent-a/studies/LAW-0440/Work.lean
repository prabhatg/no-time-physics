import Mathlib
namespace L440

theorem localWork (m g h a b d j s : ℝ) (hh : 0 < h)
    (H : m*(a-2*b+d)/h^2 + g*(a-d)/(2*h) + s = j) :
    m*((a-b)^2-(b-d)^2)/(2*h^2) + s*(a-d)/2 =
    j*(a-d)/2 - g*(a-d)^2/(4*h) := by
  have hh0 : h ≠ 0 := hh.ne'
  calc
    _ = (m*(a-2*b+d)/h^2 + g*(a-d)/(2*h) + s)*(a-d)/2 - g*(a-d)^2/(4*h) := by
      field_simp <;> ring
    _ = _ := by rw [H]

theorem energy (x y : ℝ) : x*y = ((x+y)/2)^2 - (x-y)^2/4 := by ring
theorem squareLoss (v b : ℝ) (hb : 0 ≤ b) : 0 ≤ b*v^2 :=
  mul_nonneg hb (sq_nonneg v)
theorem phase (k a : ℝ) (hk : 0 < k) : k*(a/k) = a := by
  field_simp
theorem anchor (b g : ℝ) : (1/g)*b*(1/g) = b/g^2 := by
  simp only [div_eq_mul_inv, inv_pow]
  ring
theorem rowSum (x y t : ℝ) : ((x+t)-(y+t)) = x-y := by ring
theorem reciprocal (x y a : ℝ) (hx : 0 < x) (hy : 0 < y) (ha : 0 < a)
    (h : x < y) : a/y < a/x :=
  div_lt_div_of_pos_left ha hx h
theorem divMetricFails : (1:ℝ)/(3/2) > 1/6 + 1/6 := by norm_num
theorem hittable (x y z t : ℝ) (h : x*t ≥ y*z) (ht : 0 < t) :
    x ≥ (y*z)/t := (div_le_iff₀ ht).mpr h
theorem logRule (x y z : ℝ) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (h : x*y ≤ z) : -Real.log z ≤ -Real.log x + -Real.log y := by
  have l := Real.log_le_log (mul_pos hx hy) h
  rw [Real.log_mul hx.ne' hy.ne'] at l
  linarith
theorem twoOutlets (p q a b : ℝ) :
    (p^2+a^2)*(q^2+b^2)-(p*q+a*b)^2 = (p*b-q*a)^2 := by ring
theorem traceSplit (s t : ℝ) :
    (2*s + t^2)/60 = (s-t^2/3)/30 + t^2/36 := by ring
theorem smallCorrection (x : ℝ) (h : 0 ≤ x) (k : x ≤ 1) :
    5*x*(1+x/4) ≤ 2*(1+73*x/24+37*x^2/96) := by
  nlinarith [mul_nonneg h (sub_nonneg.mpr k)]
theorem radialFlux (x : ℝ) (h : 0 ≤ x) (k : x ≤ 1) :
    1/6 + 5*x*(1+x/4)/(576*(1+73*x/24+37*x^2/96)) < 171/1000 := by
  have ht := smallCorrection x h k
  have hp : 0 < (1+73*x/24+37*x^2/96) := by positivity
  have h2 : 5*x*(1+x/4)/(576*(1+73*x/24+37*x^2/96)) ≤ 2/576 := by
    rw [div_le_iff₀ (by positivity)]
    linarith
  linarith
theorem fixedSum (a b : ℝ) (h : a+b=1) : a+b/6 = 1-5*b/6 := by linarith
theorem cut (a b : ℝ) : a/16 > b ↔ a > 16*b := by constructor <;> intro h <;> linarith
end L440
#print axioms L440.localWork
#print axioms L440.energy
#print axioms L440.squareLoss
#print axioms L440.phase
#print axioms L440.anchor
#print axioms L440.rowSum
#print axioms L440.reciprocal
#print axioms L440.divMetricFails
#print axioms L440.hittable
#print axioms L440.logRule
#print axioms L440.twoOutlets
#print axioms L440.traceSplit
#print axioms L440.smallCorrection
#print axioms L440.radialFlux
#print axioms L440.fixedSum
#print axioms L440.cut
