import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Spectrum

-- Near-cone L¹ mass and the exponentially damped far tail can both be made small.
theorem squeeze (F : ℝ → ℝ) (h : ∀ e : ℝ, 0<e →
    ∃ Z, ∀ z, Z ≤ z → ∃ c d : ℝ, c < e/2 ∧ d < e/2 ∧ |z*F z| ≤ c+d) :
    ∀ e : ℝ, 0<e → ∃ Z, ∀ z, Z ≤ z → |z*F z| < e := by
  intro e he
  obtain ⟨Z,hZ⟩ := h e he
  refine ⟨Z,fun z hzz => ?_⟩
  obtain ⟨u,v,hu,hv,hf⟩ := hZ z hzz
  linarith

theorem noPositive (F : ℝ → ℝ) (S M : ℝ) (hs : 0≤S) (hm : 0<M)
    (tail : ∀ e : ℝ, 0<e → ∃ Z, ∀ z, Z ≤ z → |z*F z| < e)
    (pole : ∀ z, 0<z → M/(z+S) ≤ F z) : False := by
  obtain ⟨Z,hZ⟩ := tail (M/2) (by linarith)
  let z := max Z (S+1)
  have hz : Z ≤ z := le_max_left _ _
  have hS : S+1 ≤ z := le_max_right _ _
  have pos : 0<z := by linarith
  have h := pole z pos
  rw [div_le_iff₀ (by linarith : 0<z+S)] at h
  have hf : 0 ≤ F z := le_trans (by positivity) (pole z pos)
  have ht := (abs_lt.mp (hZ z hz)).2
  nlinarith

-- Exact finite spectral budgets when the contact has been removed.
theorem missingWeight (Z P N : ℝ) (p : 0 ≤ P) (sum : Z+P-N=0) :
    Z ≤ N := by linarith
theorem signTransfer (a b d : ℝ) (h : b≠0)
    (hd : d=(1+2*a)^2+4*b^2) :
    0<b*(b+b/(2*d)) := by
  have h1 : 0<d := by nlinarith [sq_nonneg (1+2*a),sq_pos_of_ne_zero h]
  rw [mul_add,mul_div_assoc']
  rw [← sq]
  have hp := sq_pos_of_ne_zero h
  positivity
theorem mobius (r i x : ℝ) :
    i*(1+x*r)-r*(x*i)=i := by ring
theorem massless (g : ℝ) (h : 1+2*g≠0) :
    (1+g)*(1+4*g)/(2*(1+2*g))=g+3/4-1/(4*(1+2*g)) := by
  field_simp
  ring
theorem linearEnergy (v g m f : ℝ) (hm : 0≤m) :
    0≤v^2+g^2+m*f^2 := by positivity
-- On shell, local balance of signed scalar energy at one point, one flux component.
theorem stress (v a g j k m f e : ℝ) (h : a-k+m*f=0) :
    e*(v*a+g*j+m*f*v)-e*(j*g+v*k)=0 := by
  rw [show a=k-m*f by linarith]
  ring
theorem tree (z m x : ℝ) (hz : 0<z) (hm : 0≤m)
    (eq : x=(1-m*x)/z) : x=1/(z+m) := by
  rw [eq_div_iff (by linarith : z≠0)] at eq
  rw [eq_div_iff (by linarith : z+m≠0)]
  nlinarith
theorem shot (p b v : ℝ) (hp : 0<p) (budget : b^2 ≤ p*(v+b^2)) :
    b^2*(1-p)/p ≤ v := by
  rw [div_le_iff₀ hp]
  nlinarith
theorem second (k m C D : ℝ) (hk : 0<k) (hm : 0<m) :
    k*((m^4/k)*C/(2*m^4)+((m^4/k)*C+4*m^2*D)/(2*(m^4+4*m^2*k))) =
    (1+D)/2+m^4*((C-1)/(2*m^4)+(C-D)/(2*(m^4+4*m^2*k))) := by
  field_simp
  ring
theorem rates (k r m : ℝ) (hk : 0<k) (hr : k*r=m^2) : 2*m ≤ k+r := by
  apply le_of_mul_le_mul_left _ hk
  nlinarith [sq_nonneg (k-m)]
end Spectrum
#print axioms Spectrum.squeeze
#print axioms Spectrum.noPositive
#print axioms Spectrum.missingWeight
#print axioms Spectrum.signTransfer
#print axioms Spectrum.mobius
#print axioms Spectrum.massless
#print axioms Spectrum.linearEnergy
#print axioms Spectrum.stress
#print axioms Spectrum.tree
#print axioms Spectrum.shot
#print axioms Spectrum.second
#print axioms Spectrum.rates
