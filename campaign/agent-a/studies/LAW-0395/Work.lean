import Mathlib
set_option maxHeartbeats 2000000
namespace L395
open Real
-- First law for differentiable eigenvalue paths on a fixed finite support.
theorem term (f : ℝ → ℝ) (v : ℝ) (h : HasDerivAt f v 0) (hp : 0 < f 0) :
    HasDerivAt (fun t => -(f t * log (f t))) (-log (f 0)*v-v) 0 := by
  have a := (h.mul (h.log hp.ne')).neg
  convert a using 1
  field_simp [hp.ne']
  <;> ring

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

-- Matching a physical energy on every transfer is the affine Gibbs condition.
theorem gaps {n : ℕ} (K E : Fin (n+1) → ℝ) (β : ℝ) :
    (∀ i j, K i-K j = β*(E i-E j)) ↔ ∃ c, ∀ i, K i = β*E i+c := by
  constructor
  · intro h
    exact ⟨K 0-β*E 0, fun i => by linarith [h i 0]⟩
  · rintro ⟨c,h⟩ i j
    rw [h i,h j]
    ring

theorem blind {n : ℕ} (h v : Fin n → ℝ)
    (constant : ∀ i j, h i=h j) (s : ∑ i, v i=0) :
    ∑ i, h i*v i=0 := by
  cases n with
  | zero => simp
  | succ k =>
    calc
      _ = ∑ i, h 0*v i := Finset.sum_congr rfl fun i _ => by rw [constant i 0]
      _ = 0 := by rw [← Finset.mul_sum, s, mul_zero]

theorem response (A E η β : ℝ) (e : η*A + β*E=0) (h : η ≠ 0) :
    A= -β*E/η := by
  apply (eq_div_iff h).2
  linarith

-- Two equal calibrations need not determine a third energy gap.
theorem equalEnergy (x y z : ℝ) :
    x-2*y+z=0 ↔ y-x=z-y := by constructor <;> intro h <;> linarith

theorem patch : (3:ℕ)^24=282429536481 := by decide

#print axioms term
#print axioms firstLaw
#print axioms gaps
#print axioms blind
#print axioms response
#print axioms equalEnergy
#print axioms patch
end L395
