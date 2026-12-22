import Mathlib
namespace L423

-- Energies in units of the trusted gap. The input Cauchy bound is physical.
theorem circle (e b : ℝ) (hb : b^2 ≤ e*(1-e)) :
    (2*b)^2 + (1-2*e)^2 ≤ 1 := by nlinarith

theorem pair (t : ℝ) :
    ((1+t)^2/(2*(1+t^2))-1/2)^2 = (t^2/(1+t^2))*(1-t^2/(1+t^2)) := by
  have h : 0 < 1+t^2 := by positivity
  field_simp
  <;> ring

theorem pooled (w e f : ℝ) :
    (w*e+(1-w)*f)*(1-(w*e+(1-w)*f)) -
    (w*(e*(1-e))+(1-w)*(f*(1-f))) = w*(1-w)*(e-f)^2 := by ring

-- Delta value d, excitation price l; x and y are the two Bloch coordinates.
theorem disk (d l x y : ℝ) :
    (d*x+l*y)^2+(d*y-l*x)^2=(d^2+l^2)*(x^2+y^2) := by ring

theorem penalty (d l x y R : ℝ) (hu : x^2+y^2 ≤ 1)
    (hs : R^2=d^2+l^2) (hp : 0 ≤ R) : d*x+l*y ≤ R := by
  have h := mul_le_mul_of_nonneg_left hu (show 0 ≤ d^2+l^2 by positivity)
  have h2 : (d*x+l*y)^2 ≤ R^2 := by
    nlinarith [disk d l x y, sq_nonneg (d*y-l*x)]
  by_contra! h3
  nlinarith

-- If the node's charge is bounded this also controls the total objective.
theorem budget (v r l cost cap : ℝ) (h : r-l*cost ≤ v)
    (hl : 0 ≤ l) (hc : cost ≤ cap) : r ≤ v+l*cap := by
  linarith [mul_le_mul_of_nonneg_left hc hl]

-- Renewal inequality and top eigenvalue certificate for the energy test.
theorem renewal (p V A D x e : ℝ) :
    (p*(A+D*x)+(1-p)*(1-e)*V ≤ V) ↔
    (p*(A+D*x) ≤ (p+(1-p)*e)*V) := by
  constructor <;> intro h <;> linarith

theorem certificate (p V A D t : ℝ)
    (h : 4*(V-A)*(V-p*A)=p*D^2) :
    4*(V-p*A)*(V*(p+t^2)-p*(A*(1+t^2)+D*t)) =
    (2*(V-p*A)*t-p*D)^2 := by
  linear_combination p*h

theorem bound (p V A D t : ℝ)
    (h : 4*(V-A)*(V-p*A)=p*D^2) (hp : p*A < V) :
    p*(A*(1+t^2)+D*t) ≤ V*(p+t^2) := by
  have hz : 0 < 4*(V-p*A) := by linarith
  apply sub_nonneg.mp
  apply nonneg_of_mul_nonneg_right _ hz
  rw [certificate p V A D t h]
  exact sq_nonneg _

theorem eigen (p A D r : ℝ) (h : r^2=(1-p)^2*A^2+p*D^2) :
    let V := ((1+p)*A+r)/2
    4*(V-A)*(V-p*A)=p*D^2 := by
  dsimp
  linear_combination h

theorem memory (r : ℝ) : (1-r)^2+r^2+2*r*(1-r)=1 := by ring

theorem odds (x y : ℝ) (h : x=y) (hy : y ≠ 0) : x/y=1 := by
  rw [h, div_self hy]

-- Components may be obtained by separating real and imaginary parts.
-- v is the vector after acting with the exterior guess contraction.
theorem guessing {ι : Type} [Fintype ι] (u v : ι → ℝ) (e p : ℝ)
    (hu : ∑ i, (u i)^2 = 1-e)
    (hv : ∑ i, (v i)^2 ≤ e)
    (hp : p = 1/2 + ∑ i, u i * v i) :
    p ≤ 1/2 + Real.sqrt (e*(1-e)) := by
  let b := ∑ i, u i * v i
  have hcs : b^2 ≤ (∑ i, (u i)^2)*(∑ i, (v i)^2) := by
    unfold b
    exact Finset.sum_mul_sq_le_sq_mul_sq Finset.univ u v
  have hh : 0 ≤ 1-e := by rw [← hu]; positivity
  rw [hu] at hcs
  have he : b^2 ≤ e*(1-e) := by
    rw [mul_comm e]
    exact hcs.trans (mul_le_mul_of_nonneg_left hv hh)
  rw [hp]
  have hsq := Real.sqrt_le_sqrt he
  rw [Real.sqrt_sq_eq_abs] at hsq
  exact add_le_add (le_refl _) ((le_abs_self b).trans hsq)

end L423
#print axioms L423.circle
#print axioms L423.pair
#print axioms L423.pooled
#print axioms L423.disk
#print axioms L423.penalty
#print axioms L423.budget
#print axioms L423.renewal
#print axioms L423.certificate
#print axioms L423.bound
#print axioms L423.eigen
#print axioms L423.memory
#print axioms L423.odds
#print axioms L423.guessing
