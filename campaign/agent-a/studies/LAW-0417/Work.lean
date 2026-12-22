import Mathlib
namespace L417
open scoped ComplexConjugate

-- Entrywise CP after interchange, and covariance under multiplication.
def cp {n : Type} (s : Equiv.Perm n) (M : Matrix n n ℂ) : Matrix n n ℂ :=
  Matrix.of fun i j => conj (M (s i) (s j))

theorem cpMul {n : Type} [Fintype n] (s : Equiv.Perm n) (M N : Matrix n n ℂ) :
    cp s (M * N) = cp s M * cp s N := by
  ext i j : 1
  simp only [cp, Matrix.of_apply, Matrix.mul_apply, map_sum, map_mul]
  exact (Equiv.sum_comp s (fun k => conj (M (s i) k) * conj (N k (s j)))).symm

theorem cpInvolution {n : Type} (s : Equiv.Perm n) (h : ∀ i, s (s i) = i)
    (M : Matrix n n ℂ) : cp s (cp s M) = M := by
  ext i j : 1
  simp [cp, h]

theorem cpProduct {n : Type} [Fintype n] (s : Equiv.Perm n) (M N : Matrix n n ℂ)
    (u : cp s M = M) (v : cp s N = N) : cp s (M * N) = M * N := by
  rw [cpMul,u,v]

theorem realTrace {n : Type} [Fintype n] (s : Equiv.Perm n) (M : Matrix n n ℂ)
    (h : cp s M = M) : conj (∑ i, M i i) = ∑ i, M i i := by
  rw [map_sum, ← Equiv.sum_comp s (fun i => conj (M i i))]
  change (∑ i, cp s M i i) = _
  rw [h]

-- Under P K on Majorana amplitudes the conjugate pair has equal moduli.
theorem muTau (x y : ℂ) (h : y = conj x ∨ y = -conj x) : ‖y‖ = ‖x‖ := by
  rcases h with rfl | rfl <;> simp

theorem signedSquare (x : ℂ) (h : x = conj x ∨ x = -conj x) :
    conj (x^2) = x^2 := by
  rw [map_pow]
  rcases h with h | h
  · rw [← h]
  · have e : conj x = -x := by simpa using (congrArg Neg.neg h).symm
    rw [e]; ring

theorem atmospheric (s c : ℝ) (hc : c ≠ 0) (h : s*c=(1-s)*c) :
    s=1/2 := by
  linarith [mul_right_cancel₀ hc h]

theorem dirac (a b z : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (h : a^2+b^2+2*a*b*z=a^2+b^2-2*a*b*z) : z=0 := by
  have e : (2*a*b)*z=0 := by linarith
  exact (mul_eq_zero.mp e).resolve_left (by exact mul_ne_zero (mul_ne_zero (by norm_num) ha) hb)

theorem area (a b c d : ℝ) :
    ((a^2+b^2)-(c^2+d^2))^2+4*(a*c+b*d)^2+4*(a*d-b*c)^2 =
    (a^2+b^2+c^2+d^2)^2 := by ring

theorem heavyElimination (L a r d : ℝ) :
    (L-a)*(r-d)+(a-d)*(r-d)=(L-d)*(r-d) := by ring

theorem noTwoRoots (a b p q r : ℝ)
    (f : 1+(r-a)*p=0) (g : 1+(r-b)*q=0)
    (h : p-q+(a-b)*p*q ≠ 0) : False := by
  apply h
  linear_combination p*g - q*f

theorem cpSilent (a : ℂ) (h : conj a = a) : a.im=0 := by
  have e := congrArg Complex.im h
  simp only [Complex.conj_im] at e
  linarith

end L417
#print axioms L417.cpMul
#print axioms L417.cpInvolution
#print axioms L417.cpProduct
#print axioms L417.realTrace
#print axioms L417.muTau
#print axioms L417.signedSquare
#print axioms L417.atmospheric
#print axioms L417.dirac
#print axioms L417.area
#print axioms L417.heavyElimination
#print axioms L417.noTwoRoots
#print axioms L417.cpSilent
