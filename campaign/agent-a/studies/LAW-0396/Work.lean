import Mathlib
set_option maxHeartbeats 2000000
namespace L396
open Real
-- First law for differentiable eigenvalue paths on a fixed finite support.
theorem term (f : ℝ → ℝ) (v : ℝ) (h : HasDerivAt f v 0) (hp : 0 < f 0) :
    HasDerivAt (fun t => -(f t * log (f t))) (-log (f 0)*v-v) 0 := by
  have a := (h.mul (h.log hp.ne')).neg
  convert a using 1
  field_simp [hp.ne']
  ring

theorem firstLaw {n : ℕ} (f : Fin n → ℝ → ℝ) (v : Fin n → ℝ)
    (h : ∀ i, HasDerivAt (f i) (v i) 0) (hp : ∀ i, 0 < f i 0)
    (trace : ∑ i, v i = 0) :
    HasDerivAt (fun t => ∑ i, -(f i t * log (f i t)))
      (∑ i, -log (f i 0)*v i) 0 := by
  have a : HasDerivAt (fun t => ∑ i, -(f i t * log (f i t)))
      (∑ i, (-log (f i 0)*v i-v i)) 0 :=
    HasDerivAt.sum (u := Finset.univ) fun i _ => term (f i) (v i) (h i) (hp i)
  rw [Finset.sum_sub_distrib, trace, sub_zero] at a
  exact a

-- A finite boost must predict every transfer, not just share eigenvectors.
theorem boost {n : ℕ} (K B : Fin (n+1) → ℝ) :
    (∀ i j, K i - K j = 2*π*(B i-B j)) ↔ ∃ c, ∀ i, K i=2*π*B i+c := by
  constructor
  · intro h
    exact ⟨K 0-2*π*B 0, fun i => by linarith [h i 0]⟩
  · rintro ⟨c,h⟩ i j
    rw [h i,h j]
    ring

theorem transfer (k₁ k₂ b₁ b₂ : ℝ) (h : b₁ ≠ 0) :
    (∃ θ, k₁=θ*b₁ ∧ k₂=θ*b₂) ↔ k₁*b₂=k₂*b₁ := by
  constructor
  · rintro ⟨θ,rfl,rfl⟩
    ring
  · intro e
    refine ⟨k₁/b₁, ?_, ?_⟩
    · field_simp
    · field_simp
      nlinarith

theorem wedge (r v s : ℝ) (hv : v ≠ 0) (hr : r ≠ 0) :
    v*(2*π*r*s/v)/r = 2*π*s := by
  field_simp
  ring

-- stationarity recurrence on consecutive bond coefficients
theorem recurrence (a b c d R u w : ℝ) (h : w ≠ 0)
    (r : u= -R*w) (eq : w*(a-d)+u*(b-c)=0) :
    d=R*c-R*b+a := by
  rw [r] at eq
  apply mul_left_cancel₀ h
  linarith

theorem recoil (g k q b : ℝ) : (-k*q-g*b)+(k*q+g*b)=0 := by ring
theorem power (g k q b v : ℝ) :
    v*(-k*q-g*b)+k*q*v+g*b*v=0 := by ring
theorem turn (k g b c q r : ℝ) (eq : k*q+g*b=0)
    (t : k*(r+q)+2*g*c=0) : k*(r-q)= -2*g*(c-b) := by linarith

theorem continuity (x y z : ℝ) : (x-y)+(y-z)=x-z := by ring

#print axioms term
#print axioms firstLaw
#print axioms boost
#print axioms transfer
#print axioms wedge
#print axioms recurrence
#print axioms recoil
#print axioms power
#print axioms turn
#print axioms continuity
end L396
