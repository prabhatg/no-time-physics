import Mathlib
noncomputable section
namespace L369
open Finset

theorem coeff (ρ s j t : ℝ) :
    ρ^2 - 2*j + t - (-ρ+s)^2/2 =
      ρ^2/2 + 2*(1/2:ℝ)*ρ*s - s^2/2 - 2*j + t := by ring

theorem beams (x : ℝ) :
    1/2 + 2*(1/2:ℝ) - 1/2 - 2*x + x^2 = (1-x)^2 := by ring

theorem einsteinPoint (L g m δ : ℝ)
    (h : (L-g-δ-2*m)^2 ≤ 9*g*m) (a : g=0) (b : m=0) (c : δ=0) :
    L=0 := by
  subst g; subst m; subst δ
  nlinarith [sq_nonneg L]

theorem traceSplit (a b I J : ℝ) :
    a*(I-J/3)-b*J/6 = a*I-(2*a+b)*J/6 := by ring

theorem density (a b : ℝ) :
    2*(a*(1-1/3)-b/6) = (4*a-b)/3 := by ring

theorem excess (a b : ℝ) :
    (4*a-b)/3-1-4*(a-1)/3=(1-b)/3 := by ring

theorem logConflict (e a b : ℝ) (he : 0<e) (hb : b*(1-32*e)=1)
    (hd : 0<1-32*e) : (4*a-b)/3-1 < 4*(a-1)/3 := by
  have h : 1 < b := by
    apply lt_of_mul_lt_mul_right _ hd.le
    linarith
  linarith

theorem logDensity (e a b : ℝ) (ha : a*(1-e)=1) (hb : b*(1-32*e)=1) :
    (4*a-b-3)*(1-e)*(1-32*e) = -28*e-96*e^2 := by
  linear_combination 4*(1-32*e)*ha - (1-e)*hb

theorem lens (x : ℝ) :
    (1-x)^4*(1+4*x+x^2) = 1-9*x^2+16*x^3-9*x^4+x^6 := by ring

theorem mellin (z : ℝ) :
    (z+2)*(z+3)*(z+4)*(z+6) - 9*z*(z+3)*(z+4)*(z+6)
    +16*z*(z+2)*(z+4)*(z+6)-9*z*(z+2)*(z+3)*(z+6)
    +z*(z+2)*(z+3)*(z+4) = 144 := by ring

theorem lower (t : ℝ) (ht : 0 ≤ t) :
    0 < 4*t^4/3+148*t^3/3+665*t^2+3836*t+7874 := by positivity

theorem pressure (ρ p : ℝ) : ρ^2+3*p^2-(-ρ+3*p)^2/2 =
    ρ^2/2+3*ρ*p-3*p^2/2 := by ring

theorem charge (E W H : ℝ) : (E-W-H)+W+H=E := by ring

-- Rotation selection for finitely many stress contributions.  A single
-- rotation can distinguish helicity transfer 4 from each rank-two weight.
theorem selection {ι : Type} (s : Finset ι) (a w : ι → ℂ) (v : ℂ)
    (different : ∀ i ∈ s, w i ≠ v)
    (cov : ∀ i ∈ s, w i * a i = v * a i) :
    ∑ i ∈ s, a i = 0 := by
  apply Finset.sum_eq_zero
  intro i hi
  have he : (w i-v)*a i=0 := by rw [sub_mul, cov i hi, sub_self]
  exact (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr (different i hi))

theorem rotation (z : ℂ) (h : z^4 = -1) (n : Fin 5) : z^n.val ≠ z^6 := by
  have h2 : z^6 = -z^2 := by linear_combination z^2*h
  have nz : z ≠ 0 := by
    intro hz
    simp [hz] at h
  rw [h2]
  intro e
  fin_cases n <;> norm_num at e
  · have hh : (2:ℂ)=0 := by linear_combination (1-z^2)*e + h
    norm_num at hh
  · have hz : 1+z=0 := (mul_eq_zero.mp (show z*(1+z)=0 by linear_combination e)).resolve_left nz
    rw [show z = -1 by linear_combination hz] at h
    norm_num at h
  · have hq : z^2=0 := by linear_combination e/2
    exact (pow_ne_zero 2 nz) hq
  · have hz : z+1=0 := (mul_eq_zero.mp (show z^2*(z+1)=0 by linear_combination e)).resolve_left (pow_ne_zero 2 nz)
    rw [show z = -1 by linear_combination hz] at h
    norm_num at h
  · have hz : z^2=1 := by linear_combination e-h
    rw [show z^4=(z^2)^2 by ring,hz] at h
    norm_num at h

theorem wwFinite {ι : Type} (s : Finset ι) (a : ι → ℂ) (m : ι → Fin 5)
    (z : ℂ) (h : z^4 = -1)
    (cov : ∀ i ∈ s, z^(m i).val * a i = z^6 * a i) :
    ∑ i ∈ s, a i = 0 :=
  selection s a (fun i => z^(m i).val) (z^6) (fun i _ => rotation z h (m i)) cov

end L369
#print axioms L369.coeff
#print axioms L369.beams
#print axioms L369.einsteinPoint
#print axioms L369.traceSplit
#print axioms L369.density
#print axioms L369.excess
#print axioms L369.logConflict
#print axioms L369.logDensity
#print axioms L369.lens
#print axioms L369.mellin
#print axioms L369.lower
#print axioms L369.pressure
#print axioms L369.charge
#print axioms L369.selection
#print axioms L369.rotation
#print axioms L369.wwFinite
